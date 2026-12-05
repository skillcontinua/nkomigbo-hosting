from django.db import models
import math
from datetime import datetime, timedelta, date

# =========================================================================
# AMUZHI IGBO CALENDAR - CORRECTED PER YOUR NOTE (Renamed amujz → Amuzhi)
# [STRIPPED 73 bytes]
# - 13 months, each 28 days = 364 days
# - 7th month is 29 days to agree with Gregorian => 365 days
# - Ọnwa Mbụ (first month) begins new moon observed 3rd week February, 28 days
# - Every 4th year = leap year (Gregorian leap), February = Ọnwa Mbụ made 29 days => 366
# - Hybrid Lunisolar: Gregorian only reference overlay
# - Moon ref: 2000-01-06 18:14 UTC, synodic 29.53058867
# - Market days: Eke, Orie, Afo, Nkwo - 4-day week Izu
# - With tides upgrade (Bonny, Opobo, Brass, Calabar, Lagos, etc)
# =========================================================================

SYNODIC_MONTH = 29.53058867
REF_NEW_MOON = datetime(2000, 1, 6, 18, 14, 0)

# Month registry - from PHP IgboCalendarYear.php
MONTH_REGISTRY = {
    1: {'name': 'Ọnwa Mbụ', 'gloss': 'First Moon', 'theme': 'New beginnings'},
    2: {'name': 'Ọnwa Abụọ', 'gloss': 'Second Moon', 'theme': 'Stability'},
    3: {'name': 'Ọnwa Ife Eke', 'gloss': 'Light of Eke', 'theme': 'Awakening'},
    4: {'name': 'Ọnwa Anọ', 'gloss': 'Fourth Moon', 'theme': 'Growth'},
    5: {'name': 'Ọnwa Agwụ', 'gloss': 'Moon of Agwụ', 'theme': 'Spiritual insight'},
    6: {'name': 'Ọnwa Ifejiọkụ', 'gloss': 'Yam Deity Moon', 'theme': 'Agriculture'},
    7: {'name': 'Ọnwa Alọm Chi', 'gloss': 'Personal Spirit', 'theme': 'Reflection - 29 days to agree Gregorian'},
    8: {'name': 'Ọnwa Ilo Mmụọ', 'gloss': 'Spirits Retreat', 'theme': 'Cleansing'},
    9: {'name': 'Ọnwa Ana', 'gloss': 'Earth Moon', 'theme': 'Grounding'},
    10: {'name': 'Ọnwa Okike', 'gloss': 'Creation', 'theme': 'Renewal'},
    11: {'name': 'Ọnwa Ajana', 'gloss': 'Harvest Cleansing', 'theme': 'Harvest'},
    12: {'name': 'Ọnwa Ede Ajana', 'gloss': 'End of Ajana', 'theme': 'Completion'},
    13: {'name': 'Ọnwa Ụzọ Alụsị', 'gloss': 'Path of Deities', 'theme': 'Transition'},
}

MARKET_CYCLE = ['Eke', 'Orie', 'Afo', 'Nkwo']

def moon_phase_fraction(d):
    if isinstance(d, datetime):
        dt = d
    else:
        dt = datetime(d.year, d.month, d.day, 12, 0)
    days = (dt - REF_NEW_MOON).total_seconds() / 86400.0
    age = days % SYNODIC_MONTH
    if age < 0:
        age += SYNODIC_MONTH
    return age / SYNODIC_MONTH

def moon_phase_info(d):
    phase = moon_phase_fraction(d)
    illum = 0.5 * (1 - math.cos(2 * math.pi * phase))
    buckets = [
        ('🌑','New Moon'),('🌒','Waxing Crescent'),('🌓','First Quarter'),
        ('🌔','Waxing Gibbous'),('🌕','Full Moon'),('🌖','Waning Gibbous'),
        ('🌗','Last Quarter'),('🌘','Waning Crescent'),
    ]
    idx = int(phase * 8)
    if idx > 7:
        idx = 7
    return {'symbol': buckets[idx][0], 'stage': buckets[idx][1], 'illum': int(round(illum*100)), 'phase': phase}

def is_gregorian_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return (year % 4 == 0)

def days_in_igbo_month(month_index, is_leap):
    # YOUR CORRECTION:
    # 7th month always 29 days to agree Gregorian (364+1=365)
    # Every 4th year leap: February = Ọnwa Mbụ (1st month) made 29 days (365+1=366)
    if month_index == 7:
        return 29
    if month_index == 1 and is_leap:
        return 29
    return 28

def igbo_year_start_new_moon(greg_year):
    # Ọnwa Mbụ begins new moon observed 3rd week February
    for day in range(15, 22):
        try:
            test_date = date(greg_year, 2, day)
            info = moon_phase_info(test_date)
            if info['illum'] < 10: # Near new moon
                return test_date
        except:
            continue
    return date(greg_year, 2, 18) # Fallback 3rd week Feb

class AmuzhiYear(models.Model):
    gregorian_year = models.IntegerField(unique=True)
    igbo_year = models.IntegerField() # Nri calendar
    is_leap = models.BooleanField(default=False) # Every 4th year Gregorian leap
    year_start_gregorian = models.DateField() # Observed new moon 3rd week Feb
    anchor_market_day = models.CharField(max_length=10, default='Afo') # Eke Orie Afo Nkwo
    reference_chart_id = models.IntegerField(default=1) # 112 charts Silver Eze 0001-8064

    def save(self, *args, **kwargs):
        if not self.is_leap:
            self.is_leap = is_gregorian_leap_year(self.gregorian_year)
        if not self.year_start_gregorian:
            self.year_start_gregorian = igbo_year_start_new_moon(self.gregorian_year)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.gregorian_year} = Igbo {self.igbo_year} {'Leap 366' if self.is_leap else '365'} - Start {self.year_start_gregorian}"

    class Meta:
        ordering = ['gregorian_year']

class AmuzhiMonth(models.Model):
    year = models.ForeignKey(AmuzhiYear, on_delete=models.CASCADE, related_name='months')
    number = models.IntegerField() # 1-13
    name_igbo = models.CharField(max_length=50)
    gloss = models.CharField(max_length=50, blank=True)
    theme = models.CharField(max_length=50, blank=True)
    days_in_month = models.IntegerField(default=28)
    gregorian_start = models.DateField()
    gregorian_end = models.DateField()

    def __str__(self):
        return f"{self.year.gregorian_year} {self.name_igbo} ({self.days_in_month} days) {self.gregorian_start} - {self.gregorian_end}"

    class Meta:
        ordering = ['year', 'number']
        unique_together = ['year', 'number']

class MarketDay(models.Model):
    MARKET_CHOICES = [('EKE','Eke'),('ORIE','Orie'),('AFO','Afo'),('NKWO','Nkwo')]
    date_gregorian = models.DateField(unique=True, db_index=True)
    market_day = models.CharField(max_length=10, choices=MARKET_CHOICES, db_index=True)
    igbo_day = models.IntegerField() # 1-28/29
    month = models.ForeignKey(AmuzhiMonth, on_delete=models.CASCADE, related_name='days')
    weekday = models.CharField(max_length=20, blank=True) # Monday etc Gregorian ref
    moon_symbol = models.CharField(max_length=10, blank=True) # 🌑 etc
    moon_stage = models.CharField(max_length=30, blank=True)
    illumination = models.IntegerField(default=0)
    # Tides upgrade - you wanted tides to Amuzhi
    high_tide = models.TimeField(null=True, blank=True)
    low_tide = models.TimeField(null=True, blank=True)
    tide_height_m = models.FloatField(null=True, blank=True)
    tide_location = models.CharField(max_length=100, default="Bonny", blank=True)
    tide_advice = models.TextField(blank=True) # How tide affects market
    is_today = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.date_gregorian} {self.market_day} {self.moon_symbol} {self.month.name_igbo} Day {self.igbo_day}"

    class Meta:
        ordering = ['date_gregorian']

class AmuzhiTide(models.Model):
    # Tides to Amuzhi - your upgrade for fishermen
    date = models.DateField(db_index=True)
    market_day = models.ForeignKey(MarketDay, on_delete=models.CASCADE, null=True, blank=True, related_name='tides')
    location = models.CharField(max_length=100, db_index=True) # Bonny, Opobo, Brass, Calabar, Lagos, Mombasa
    high_tide = models.TimeField()
    low_tide = models.TimeField()
    height_m = models.FloatField()
    fishing_window = models.CharField(max_length=100, blank=True)
    market_effect = models.TextField(blank=True)

    class Meta:
        ordering = ['date']
import uuid

ELEMENT_MAP = {
    'Eke': {'element': 'Fire (Ọkụ)', 'direction': 'East', 'archetype': 'Pioneer, Creator & Initiator'},
    'Orie': {'element': 'Water (Mmiri)', 'direction': 'West', 'archetype': 'Trader, Harmonizer & Communicator'},
    'Afo': {'element': 'Earth (Ala)', 'direction': 'North', 'archetype': 'Builder, Healer & Custodian'},
    'Nkwo': {'element': 'Air (Ikuku)', 'direction': 'South', 'archetype': 'Seer, Philosopher & Strategist'},
}

DAY_NAME_MAP = {
    'Eke': {'M': 'Nwaeke / Okeke', 'F': 'Mgbọeke / Adaeke', 'N': 'Nwaeke'},
    'Orie': {'M': 'Okorie / Nwaorie', 'F': 'Mgbọrie / Adaorie', 'N': 'Nwaorie'},
    'Afo': {'M': 'Okafọ / Nwaafọ', 'F': 'Mgbọafọ / Adaafọ', 'N': 'Nwaafọ'},
    'Nkwo': {'M': 'Nwankwọ / Okonkwọ', 'F': 'Mgbọnkwọ / Adankwọ', 'N': 'Nwankwọ'},
}

def compute_amuzhi_birth_profile(birth_date, gender='N'):
    """Compute exact Igbo Market Day, Elemental Affinity, Amuzhi Ọnwa, Igbo Year, and Moon Phase."""
    ref = date(2024, 1, 3)  # Eke anchor (Dec 5, 2026 = Nkwo)
    market_day = MARKET_CYCLE[(birth_date - ref).days % 4]
    elem_info = ELEMENT_MAP[market_day]
    day_names = DAY_NAME_MAP[market_day]
    traditional_name = day_names.get(gender, day_names['N'])

    # Determine which Amuzhi year contains birth_date (starts 3rd week Feb)
    start_this_year = igbo_year_start_new_moon(birth_date.year)
    if birth_date >= start_this_year:
        amuzhi_greg_year = birth_date.year
        year_start = start_this_year
    else:
        amuzhi_greg_year = birth_date.year - 1
        year_start = igbo_year_start_new_moon(amuzhi_greg_year)

    is_leap = is_gregorian_leap_year(amuzhi_greg_year)
    day_offset = (birth_date - year_start).days
    if day_offset < 0:
        day_offset = 0

    igbo_month_num = 13
    igbo_day_num = 28
    cursor = 0
    for m_idx in range(1, 14):
        m_len = days_in_igbo_month(m_idx, is_leap)
        if cursor <= day_offset < cursor + m_len:
            igbo_month_num = m_idx
            igbo_day_num = (day_offset - cursor) + 1
            break
        cursor += m_len

    m_meta = MONTH_REGISTRY[igbo_month_num]
    moon = moon_phase_info(birth_date)
    # Nri calendar year offset (+1009 alignment where 2026 CE = 1035 Igbo Nri era)
    igbo_year = amuzhi_greg_year - 991

    return {
        'market_day': market_day,
        'element': elem_info['element'],
        'direction': elem_info['direction'],
        'archetype': elem_info['archetype'],
        'traditional_name': traditional_name,
        'igbo_month_num': igbo_month_num,
        'igbo_month_name': m_meta['name'],
        'igbo_month_gloss': m_meta['gloss'],
        'igbo_month_theme': m_meta['theme'],
        'igbo_day_num': igbo_day_num,
        'igbo_year': igbo_year,
        'moon_symbol': moon['symbol'],
        'moon_stage': moon['stage'],
        'moon_illum': moon['illum'],
        'weekday_gregorian': birth_date.strftime('%A'),
    }


class AmuzhiCertificate(models.Model):
    GENDER_CHOICES = [('M', 'Male (Nwoke)'), ('F', 'Female (Nwanyị)'), ('N', 'Neutral / Unspecified')]
    certificate_id = models.CharField(max_length=32, unique=True, db_index=True)
    full_name = models.CharField(max_length=160)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='N')
    birth_date = models.DateField()
    email = models.EmailField()
    market_day = models.CharField(max_length=16)
    element = models.CharField(max_length=40)
    traditional_name = models.CharField(max_length=80)
    igbo_month_name = models.CharField(max_length=60)
    igbo_day_num = models.IntegerField(default=1)
    igbo_year = models.IntegerField(default=1035)
    moon_stage = models.CharField(max_length=60)
    moon_symbol = models.CharField(max_length=16, default='🌕')
    paystack_reference = models.CharField(max_length=100, unique=True, db_index=True)
    amount_ngn = models.IntegerField(default=2500)
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.certificate_id:
            self.certificate_id = f"NK-AMZ-{date.today().year}-{uuid.uuid4().hex[:6].upper()}"
        if not self.paystack_reference:
            self.paystack_reference = f"NKAMZ_{uuid.uuid4().hex[:14].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.certificate_id} - {self.full_name} ({self.market_day})"

    class Meta:
        ordering = ['-created_at']
