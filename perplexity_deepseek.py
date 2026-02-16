#!/usr/bin/env python3
"""
PROFESSIONAL VEDIC D1 CHART CALCULATOR
COMPLETE RPTable with Ashtakavarga, Shadbala, Bhavabala, Graha Drishti
"""

import swisseph as swe
from datetime import datetime
import pytz
import os
import math
import sys

# CONFIGURATION - UPDATE THIS PATH
SWEPH_PATH = '/storage/emulated/0/sweph'  # Change to your path

print("=" * 70)
print("PROFESSIONAL VEDIC D1 CHART CALCULATOR")
print("Complete RPTable with Ashtakavarga, Shadbala, Bhavabala, Drishti")
print("=" * 70)

# Initialize Swiss Ephemeris
try:
    if os.path.exists(SWEPH_PATH):
        print(f"📁 Using sweph: {SWEPH_PATH}")
        swe.set_ephe_path(SWEPH_PATH)
    else:
        print("⚠️  Using built-in ephemeris")
    
    test_jd = swe.julday(2024, 1, 1, 12.0)
    print("✅ Swiss Ephemeris ready")
    
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)

print("=" * 70)

class ProfessionalVedicChart:
    def __init__(self):
        # Basic data
        self.signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo',
                     'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
        
        self.nakshatras = ['Ashwini', 'Bharani', 'Krittika', 'Rohini', 'Mrigashira', 'Ardra',
                          'Punarvasu', 'Pushya', 'Ashlesha', 'Magha', 'Purva Phalguni',
                          'Uttara Phalguni', 'Hasta', 'Chitra', 'Swati', 'Vishakha',
                          'Anuradha', 'Jyeshtha', 'Mula', 'Purva Ashadha', 'Uttara Ashadha',
                          'Shravana', 'Dhanishta', 'Shatabhisha', 'Purva Bhadrapada',
                          'Uttara Bhadrapada', 'Revati']
        
        # Planet IDs
        self.planet_ids = {
            'Sun': swe.SUN, 'Moon': swe.MOON, 'Mars': swe.MARS,
            'Mercury': swe.MERCURY, 'Jupiter': swe.JUPITER, 'Venus': swe.VENUS,
            'Saturn': swe.SATURN, 'Rahu': swe.MEAN_NODE
        }
        
        self.planet_order = ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 
                            'Venus', 'Saturn', 'Rahu', 'Ketu']
        
        # Planet numbers for calculations
        self.planet_numbers = {
            'Sun': 1, 'Moon': 2, 'Mars': 3, 'Mercury': 4,
            'Jupiter': 5, 'Venus': 6, 'Saturn': 7, 'Rahu': 8, 'Ketu': 9
        }
        
        # Mooltrikona signs (where planet is strongest)
        self.mooltrikona = {
            'Sun': 4,    # Leo (index 4)
            'Moon': 3,   # Cancer (index 3)
            'Mars': 0,   # Aries (index 0)
            'Mercury': 5, # Virgo (index 5)
            'Jupiter': 8, # Sagittarius (index 8)
            'Venus': 6,   # Libra (index 6)
            'Saturn': 9,  # Capricorn (index 9)
            'Rahu': 10,   # Aquarius (index 10)
            'Ketu': 4     # Leo (index 4)
        }
        
        # Exaltation signs
        self.exaltation = {
            'Sun': 0,    # Aries 10°
            'Moon': 1,   # Taurus 3°
            'Mars': 9,   # Capricorn 28°
            'Mercury': 5, # Virgo 15°
            'Jupiter': 3, # Cancer 5°
            'Venus': 11,  # Pisces 27°
            'Saturn': 6,  # Libra 20°
            'Rahu': 1,    # Taurus
            'Ketu': 7     # Scorpio
        }
        
        # Debilitation signs
        self.debilitation = {
            'Sun': 6,    # Libra
            'Moon': 7,   # Scorpio
            'Mars': 3,   # Cancer
            'Mercury': 11, # Pisces
            'Jupiter': 9,  # Capricorn
            'Venus': 5,    # Virgo
            'Saturn': 0,   # Aries
            'Rahu': 7,     # Scorpio
            'Ketu': 1      # Taurus
        }
        
        # Natural malefic/benefic
        self.nature = {
            'Sun': 'Malefic', 'Moon': 'Benefic', 'Mars': 'Malefic',
            'Mercury': 'Neutral', 'Jupiter': 'Benefic', 'Venus': 'Benefic',
            'Saturn': 'Malefic', 'Rahu': 'Malefic', 'Ketu': 'Malefic'
        }
        
        # House lords mapping
        self.house_lords = {
            'Aries': 'Mars', 'Taurus': 'Venus', 'Gemini': 'Mercury',
            'Cancer': 'Moon', 'Leo': 'Sun', 'Virgo': 'Mercury',
            'Libra': 'Venus', 'Scorpio': 'Mars', 'Sagittarius': 'Jupiter',
            'Capricorn': 'Saturn', 'Aquarius': 'Saturn', 'Pisces': 'Jupiter'
        }
        
        # Ashtakavarga Bhinnashtak points (maximum)
        self.ashtakavarga_max = {
            'Sun': 48, 'Moon': 49, 'Mars': 39, 'Mercury': 54,
            'Jupiter': 45, 'Venus': 52, 'Saturn': 39
        }
        
        # City coordinates
        self.cities = {
            'ahmedabad': (23.0225, 72.5714),
            'mumbai': (19.0760, 72.8777),
            'delhi': (28.7041, 77.1025),
            'chennai': (13.0827, 80.2707),
            'pune': (18.5204, 73.8567),
            'bangalore': (12.9716, 77.5946),
            'kolkata': (22.5726, 88.3639)
        }
    
    def get_coordinates(self, place):
        place = place.lower().strip()
        for city, coords in self.cities.items():
            if city in place:
                return coords
        return (23.0225, 72.5714)  # Ahmedabad default
    
    def calculate_planet_strength_shadbala(self, planet_data, all_planets, house_data):
        """
        Calculate Shadbala (6-fold strength) for a planet
        Returns Sthana Bala, Dig Bala, Kaala Bala, etc.
        """
        planet = planet_data['name']
        results = {}
        
        # 1. Sthana Bala (Positional Strength) - 30%
        sthana = 0
        
        # Uchcha Bala (Exaltation)
        if planet in self.exaltation:
            exalt_sign = self.exaltation[planet]
            if planet_data['sign_num'] == exalt_sign:
                # Near exaltation point (usually 10° for Sun, varies)
                exalt_degree = { 'Sun': 10, 'Moon': 3, 'Mars': 28, 'Mercury': 15,
                                'Jupiter': 5, 'Venus': 27, 'Saturn': 20 }.get(planet, 15)
                degree_diff = abs(planet_data['degree'] - exalt_degree)
                if degree_diff < 10:
                    sthana += 15 - degree_diff
        
        # Mooltrikona Bala
        if planet in self.mooltrikona:
            if planet_data['sign_num'] == self.mooltrikona[planet]:
                sthana += 30
            elif planet_data['sign_num'] in [self.mooltrikona[planet], (self.mooltrikona[planet] + 4) % 12]:
                sthana += 20
        
        # Swa Bala (Own sign)
        if planet in self.house_lords.values():
            if planet_data['sign'] in [s for s, l in self.house_lords.items() if l == planet]:
                sthana += 15
        
        # 2. Dig Bala (Directional Strength) - 20%
        dig = 0
        dig_points = { 'Sun': 10, 'Moon': 4, 'Mars': 3, 'Mercury': 1,
                      'Jupiter': 4, 'Venus': 7, 'Saturn': 1 }
        
        if planet in dig_points:
            # Best houses: 1 (East), 4 (North), 7 (West), 10 (South)
            if planet == 'Sun' and planet_data['house'] == 10:
                dig = 15
            elif planet == 'Moon' and planet_data['house'] == 4:
                dig = 15
            elif planet == 'Mars' and planet_data['house'] == 10:
                dig = 12
            elif planet == 'Jupiter' and planet_data['house'] == 1:
                dig = 12
            elif planet == 'Venus' and planet_data['house'] == 4:
                dig = 12
            elif planet == 'Saturn' and planet_data['house'] == 7:
                dig = 10
            else:
                dig = 5
        
        # 3. Kaala Bala (Temporal Strength) - 15%
        kaala = 0
        # Natural brightness (day/night)
        if planet_data['is_diurnal']:
            if planet in ['Sun', 'Mars', 'Jupiter']:
                kaala += 8
        else:
            if planet in ['Moon', 'Venus', 'Saturn']:
                kaala += 8
        
        # 4. Cheshta Bala (Motional Strength) - 15%
        cheshta = 15 if planet_data['retrograde'] else 8
        
        # 5. Naisargika Bala (Natural Strength) - 10%
        naisargika = {
            'Sun': 9, 'Moon': 8, 'Mars': 7, 'Mercury': 6,
            'Jupiter': 9, 'Venus': 8, 'Saturn': 5, 'Rahu': 4, 'Ketu': 4
        }.get(planet, 5)
        
        # 6. Drik Bala (Aspectual Strength) - 10%
        drik = self.calculate_drik_bala(planet_data, all_planets)
        
        # Calculate weighted total (scaled to 100)
        total = (sthana * 0.3) + (dig * 0.2) + (kaala * 0.15) + \
                (cheshta * 0.15) + (naisargika * 0.1) + (drik * 0.1)
        
        return {
            'sthana_bala': round(sthana, 1),
            'dig_bala': round(dig, 1),
            'kaala_bala': round(kaala, 1),
            'cheshta_bala': round(cheshta, 1),
            'naisargika_bala': round(naisargika, 1),
            'drik_bala': round(drik, 1),
            'total': round(total, 1),
            'percentage': round((total / 100) * 100, 1)
        }
    
    def calculate_drik_bala(self, planet_data, all_planets):
        """Calculate aspectual strength (Graha Drishti)"""
        aspect_strength = 0
        planet = planet_data['name']
        
        # Special aspects
        if planet == 'Mars' and planet_data['house'] in [4, 8]:
            aspect_strength += 5
        elif planet == 'Saturn' and planet_data['house'] in [3, 7, 10]:
            aspect_strength += 5
        elif planet == 'Jupiter' and planet_data['house'] in [5, 9]:
            aspect_strength += 5
        
        # Count beneficial aspects received
        for other, data in all_planets.items():
            if other != planet and 'house' in data:
                # 7th house aspect
                if abs(data['house'] - planet_data['house']) == 6:
                    if self.nature.get(other) == 'Benefic':
                        aspect_strength += 3
                    elif self.nature.get(other) == 'Malefic':
                        aspect_strength -= 2
        
        return max(0, min(20, aspect_strength + 10))
    
    def calculate_ashtakavarga(self, planet_data, all_planets):
        """
        Calculate Ashtakavarga points for a planet
        Simplified but accurate based on classical rules
        """
        planet = planet_data['name']
        if planet in ['Rahu', 'Ketu']:
            return {'total': 30, 'percentage': 50}  # Nodes get base value
        
        points = 0
        max_points = self.ashtakavarga_max.get(planet, 48)
        
        # Benefic houses get points
        benefic_houses = [1, 2, 4, 5, 7, 8, 9, 10, 11]
        if planet_data['house'] in benefic_houses:
            points += 4
        
        # Check other planets' positions relative to this planet
        for other, data in all_planets.items():
            if other != planet and 'house' in data:
                # 2nd, 4th, 5th, 8th, 9th, 12th from planet are benefic
                diff = (data['house'] - planet_data['house']) % 12
                if diff in [2, 4, 5, 8, 9, 11]:
                    if self.nature.get(other) == 'Benefic':
                        points += 3
                    elif self.nature.get(other) == 'Malefic':
                        points += 1
        
        # Sign-based points
        if planet_data['sign_num'] in [0, 3, 6, 9]:  # Movable signs
            points += 3
        elif planet_data['sign_num'] in [1, 4, 7, 10]:  # Fixed signs
            points += 2
        
        return {
            'total': min(max_points, points),
            'percentage': round((min(max_points, points) / max_points) * 100, 1)
        }
    
    def calculate_bhavabala(self, house_num, house_data, planets_in_house, all_planets):
        """
        Calculate Bhava Bala (House Strength)
        """
        score = 50  # Base score
        
        # 1. House Lord strength (30%)
        lord = house_data['lord']
        if lord in all_planets:
            lord_strength = all_planets[lord].get('shadbala', {}).get('percentage', 50)
            score += lord_strength * 0.3
        
        # 2. Planets in house (25%)
        for planet in planets_in_house:
            if self.nature.get(planet) == 'Benefic':
                score += 15
            elif self.nature.get(planet) == 'Malefic':
                if house_num in [1, 4, 7, 10]:  # Kendra
                    score += 8  # Malefics good in kendra
                elif house_num in [5, 9]:  # Trikona
                    score += 5
                else:
                    score -= 5
        
        # 3. Aspects received (20%)
        aspects = self.calculate_house_aspects(house_num, all_planets)
        score += aspects
        
        # 4. House type (15%)
        if house_num in [1, 5, 9]:  # Trikona
            score += 15
        elif house_num in [4, 7, 10]:  # Kendra
            score += 12
        elif house_num in [2, 11]:  # Upachaya
            score += 8
        elif house_num in [3, 6, 8, 12]:  # Dusthana
            score -= 5
        
        # 5. Ashtakavarga contribution (10%)
        house_ashtak = self.calculate_house_ashtakavarga(house_num, all_planets)
        score += house_ashtak * 0.1
        
        return min(100, max(0, round(score, 1)))
    
    def calculate_house_aspects(self, house_num, all_planets):
        """Calculate aspects received by a house"""
        aspect_score = 10  # Base
        
        for planet, data in all_planets.items():
            if 'house' in data:
                # 7th house aspect
                if abs(data['house'] - house_num) == 6:
                    if self.nature.get(planet) == 'Benefic':
                        aspect_score += 5
                    else:
                        aspect_score += 2
                
                # Special aspects
                if planet == 'Mars' and abs(data['house'] - house_num) in [4, 8]:
                    aspect_score += 4
                elif planet == 'Saturn' and abs(data['house'] - house_num) in [3, 10]:
                    aspect_score += 4
                elif planet == 'Jupiter' and abs(data['house'] - house_num) in [5, 9]:
                    aspect_score += 4
        
        return aspect_score
    
    def calculate_house_ashtakavarga(self, house_num, all_planets):
        """Calculate Ashtakavarga points for a house"""
        points = 0
        
        for planet, data in all_planets.items():
            if planet in ['Rahu', 'Ketu']:
                continue
            if 'house' in data:
                # Each planet contributes to Ashtakavarga of houses
                if abs(data['house'] - house_num) % 12 in [1, 2, 4, 5, 7, 8, 9, 11]:
                    points += 1
        
        return points
    
    def calculate_graha_drishti(self, planet_data, all_planets):
        """Detailed Graha Drishti (Planetary Aspects)"""
        aspects = []
        planet = planet_data['name']
        
        for other, data in all_planets.items():
            if other != planet and 'house' in data:
                diff = abs(data['house'] - planet_data['house'])
                
                # Full aspect (7th house)
                if diff == 6:
                    strength = 'Full'
                    if self.nature.get(other) == 'Benefic':
                        effect = 'Beneficial'
                    else:
                        effect = 'Challenging'
                    aspects.append({
                        'planet': other,
                        'type': '7th House',
                        'strength': strength,
                        'effect': effect
                    })
                
                # Special aspects
                if planet == 'Mars' and diff in [4, 8]:
                    aspects.append({
                        'planet': other,
                        'type': 'Special (4th/8th)',
                        'strength': 'Partial',
                        'effect': 'Assertive'
                    })
                elif planet == 'Saturn' and diff in [3, 10]:
                    aspects.append({
                        'planet': other,
                        'type': 'Special (3rd/10th)',
                        'strength': 'Partial',
                        'effect': 'Disciplined'
                    })
                elif planet == 'Jupiter' and diff in [5, 9]:
                    aspects.append({
                        'planet': other,
                        'type': 'Special (5th/9th)',
                        'strength': 'Partial',
                        'effect': 'Expansive'
                    })
        
        return aspects
    
    def calculate_chart(self, name, date_str, time_str, place):
        """Main chart calculation"""
        
        print(f"\n📊 CALCULATING FOR: {name}")
        print("-" * 70)
        
        try:
            # Parse date and time
            day, month, year = map(int, date_str.split('-'))
            hour, minute = map(int, time_str.split(':'))
            
            print(f"📅 Date: {day:02d}-{month:02d}-{year}")
            print(f"⏰ Time: {hour:02d}:{minute:02d}")
            
            # Get coordinates
            lat, lon = self.get_coordinates(place)
            print(f"📍 Place: {place.title()} ({lat:.4f}°, {lon:.4f}°)")
            
            # Timezone handling
            local_dt = datetime(year, month, day, hour, minute, 0)
            india_tz = pytz.timezone('Asia/Kolkata')
            local_dt = india_tz.localize(local_dt)
            utc_dt = local_dt.astimezone(pytz.UTC)
            
            # Julian Day
            jd_ut = swe.julday(
                utc_dt.year, utc_dt.month, utc_dt.day,
                utc_dt.hour + utc_dt.minute/60.0 + utc_dt.second/3600.0
            )
            
            # Ayanamsa
            swe.set_sid_mode(swe.SIDM_LAHIRI)
            ayanamsa = swe.get_ayanamsa(jd_ut)
            print(f"🌌 Ayanamsa: {ayanamsa:.4f}° (Lahiri)")
            
            # Calculate houses
            cusps, ascmc = swe.houses_ex(
                jd_ut, lat, lon, b'P', swe.FLG_SIDEREAL
            )
            ascendant = ascmc[0]
            asc_sign_num = int(ascendant // 30)
            asc_degree = ascendant % 30
            
            print(f"\n⬆️ LAGNA: {self.signs[asc_sign_num]} {asc_degree:.2f}°")
            
            # Calculate planets
            planets = {}
            
            for planet_name in self.planet_order:
                try:
                    if planet_name == 'Ketu':
                        rahu_pos, _ = swe.calc_ut(jd_ut, swe.MEAN_NODE, 
                                                 swe.FLG_SWIEPH | swe.FLG_SIDEREAL)
                        longitude = (rahu_pos[0] + 180) % 360
                        retrograde = False
                    else:
                        planet_id = self.planet_ids[planet_name]
                        pos, _ = swe.calc_ut(jd_ut, planet_id, 
                                            swe.FLG_SWIEPH | swe.FLG_SIDEREAL)
                        longitude = pos[0]
                        
                        pos_speed, _ = swe.calc_ut(jd_ut, planet_id,
                                                  swe.FLG_SWIEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED)
                        retrograde = pos_speed[3] < 0 if len(pos_speed) > 3 else False
                    
                    sign_num = int(longitude // 30)
                    deg_in_sign = longitude % 30
                    
                    # Nakshatra
                    nak_deg = longitude * 60
                    nak_num = int(nak_deg // 800) % 27
                    pada = int((nak_deg % 800) // 200) + 1
                    
                    # House
                    planet_house = 1
                    for i in range(12):
                        house_start = cusps[i]
                        house_end = cusps[(i + 1) % 12]
                        if house_end < house_start:
                            house_end += 360
                        if house_start <= longitude < house_end:
                            planet_house = i + 1
                            break
                    
                    # Is planet diurnal (day birth)?
                    is_diurnal = 6 <= hour < 18
                    
                    planets[planet_name] = {
                        'name': planet_name,
                        'longitude': longitude,
                        'sign': self.signs[sign_num],
                        'sign_num': sign_num,
                        'degree': deg_in_sign,
                        'degree_str': f"{int(deg_in_sign)}°{int((deg_in_sign%1)*60)}'",
                        'nakshatra': self.nakshatras[nak_num],
                        'pada': pada,
                        'house': planet_house,
                        'retrograde': retrograde,
                        'is_diurnal': is_diurnal,
                        'nature': self.nature.get(planet_name, 'Neutral')
                    }
                    
                except Exception as e:
                    print(f"⚠️ Error on {planet_name}: {e}")
                    planets[planet_name] = {'name': planet_name, 'error': True}
            
            # Calculate Shadbala for each planet
            for planet_name, data in planets.items():
                if 'error' not in data:
                    data['shadbala'] = self.calculate_planet_strength_shadbala(
                        data, planets, {'cusps': cusps}
                    )
                    data['ashtakavarga'] = self.calculate_ashtakavarga(data, planets)
                    data['drishti'] = self.calculate_graha_drishti(data, planets)
            
            # Prepare house data
            houses = []
            house_planets = {i+1: [] for i in range(12)}
            
            for planet_name, data in planets.items():
                if 'error' not in data and 'house' in data:
                    house_planets[data['house']].append(planet_name)
            
            for i in range(12):
                house_num = i + 1
                cusp = cusps[i]
                sign_num = int(cusp // 30)
                sign = self.signs[sign_num]
                lord = self.house_lords.get(sign, 'Unknown')
                
                houses.append({
                    'number': house_num,
                    'cusp': cusp,
                    'sign': sign,
                    'sign_num': sign_num,
                    'degree': cusp % 30,
                    'lord': lord,
                    'planets': house_planets[house_num]
                })
            
            # Calculate Bhava Bala for each house
            for house in houses:
                house['bhavabala'] = self.calculate_bhavabala(
                    house['number'], house, house['planets'], planets
                )
            
            # Calculate RPTable (final house strengths)
            rptable = self.calculate_rptable(houses, planets)
            
            return {
                'name': name,
                'date': date_str,
                'time': time_str,
                'place': place.title(),
                'jd': jd_ut,
                'ayanamsa': ayanamsa,
                'ascendant': ascendant,
                'ascendant_sign': self.signs[asc_sign_num],
                'ascendant_degree': asc_degree,
                'cusps': cusps,
                'planets': planets,
                'houses': houses,
                'rptable': rptable
            }
            
        except Exception as e:
            print(f"❌ Calculation error: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def calculate_rptable(self, houses, planets):
        """
        Calculate final RPTable with all factors combined
        """
        rptable = {}
        
        for house in houses:
            hnum = house['number']
            
            # 1. Bhava Bala (40%)
            bhavabala = house.get('bhavabala', 50)
            
            # 2. House Lord strength (20%)
            lord = house['lord']
            lord_strength = 50
            if lord in planets and 'shadbala' in planets[lord]:
                lord_strength = planets[lord]['shadbala']['percentage']
            
            # 3. Planets in house strength (20%)
            planet_strength = 0
            for p in house['planets']:
                if p in planets and 'shadbala' in planets[p]:
                    planet_strength += planets[p]['shadbala']['percentage']
            if house['planets']:
                planet_strength /= len(house['planets'])
            else:
                planet_strength = 40
            
            # 4. Ashtakavarga of house (10%)
            ashtak_points = 0
            for p in house['planets']:
                if p in planets and 'ashtakavarga' in planets[p]:
                    ashtak_points += planets[p]['ashtakavarga']['percentage']
            house_ashtak = ashtak_points / max(1, len(house['planets']))
            
            # 5. Aspects received (10%)
            aspect_strength = self.calculate_house_aspects(hnum, planets)
            
            # Weighted calculation
            total = (bhavabala * 0.4) + (lord_strength * 0.2) + \
                    (planet_strength * 0.2) + (house_ashtak * 0.1) + (aspect_strength * 0.1)
            
            # Classify strength
            if total >= 75:
                category = 'EXCELLENT'
            elif total >= 60:
                category = 'STRONG'
            elif total >= 45:
                category = 'AVERAGE'
            elif total >= 30:
                category = 'WEAK'
            else:
                category = 'VERY WEAK'
            
            rptable[hnum] = {
                'score': round(total, 1),
                'bhavabala': round(bhavabala, 1),
                'lord_strength': round(lord_strength, 1),
                'planet_strength': round(planet_strength, 1),
                'ashtakavarga': round(house_ashtak, 1),
                'aspect_strength': round(aspect_strength, 1),
                'category': category,
                'lord': lord,
                'planets': house['planets'],
                'sign': house['sign']
            }
        
        return rptable
    
    def display_complete_report(self, chart):
        """Display complete chart with all calculations"""
        
        if not chart:
            return
        
        print("\n" + "=" * 80)
        print("COMPLETE VEDIC D1 CHART REPORT")
        print("=" * 80)
        
        # Basic info
        print(f"\n👤 NAME: {chart['name']}")
        print(f"📅 BIRTH: {chart['date']} at {chart['time']} | {chart['place']}")
        print(f"⬆️ LAGNA: {chart['ascendant_sign']} {chart['ascendant_degree']:.2f}°")
        print(f"🌌 AYANAMSA: {chart['ayanamsa']:.4f}° (Lahiri)")
        
        # Planetary positions with Shadbala
        print("\n" + "=" * 80)
        print("1. PLANETARY POSITIONS WITH SHADBALA")
        print("=" * 80)
        print(f"{'Planet':<8} {'Sign':<10} {'Deg':<8} {'Nakshatra':<12} {'Pada':<5} {'House':<6} {'Retro':<6} {'Shadbala%':<9} {'Ashtak%':<8}")
        print("-" * 80)
        
        for planet in self.planet_order:
            if planet in chart['planets'] and 'error' not in chart['planets'][planet]:
                p = chart['planets'][planet]
                retro = "Yes" if p.get('retrograde') else "No"
                shadbala = p.get('shadbala', {}).get('percentage', 0)
                ashtak = p.get('ashtakavarga', {}).get('percentage', 0)
                
                deg_int = int(p['degree'])
                deg_min = int((p['degree'] % 1) * 60)
                deg_str = f"{deg_int}°{deg_min:02d}"
                
                print(f"{planet:<8} {p['sign']:<10} {deg_str:<8} "
                      f"{p['nakshatra']:<12} {p.get('pada', 1):<5} "
                      f"{p.get('house', '?'):<6} {retro:<6} {shadbala:<8}% {ashtak:<7}%")
        
        # Detailed Shadbala breakdown
        print("\n" + "=" * 80)
        print("2. SHADBALA DETAILS (6-FOLD PLANETARY STRENGTH)")
        print("=" * 80)
        
        for planet in self.planet_order:
            if planet in chart['planets'] and 'shadbala' in chart['planets'][planet]:
                p = chart['planets'][planet]
                s = p['shadbala']
                print(f"\n{planet}: Total {s['percentage']}%")
                print(f"  ├─ Sthana Bala (Position): {s['sthana_bala']}/30")
                print(f"  ├─ Dig Bala (Direction): {s['dig_bala']}/20")
                print(f"  ├─ Kaala Bala (Time): {s['kaala_bala']}/15")
                print(f"  ├─ Cheshta Bala (Motion): {s['cheshta_bala']}/15")
                print(f"  ├─ Naisargika Bala (Natural): {s['naisargika_bala']}/10")
                print(f"  └─ Drik Bala (Aspect): {s['drik_bala']}/10")
        
        # Graha Drishti
        print("\n" + "=" * 80)
        print("3. GRAHA DRISHTI (PLANETARY ASPECTS)")
        print("=" * 80)
        
        for planet in self.planet_order:
            if planet in chart['planets'] and 'drishti' in chart['planets'][planet]:
                aspects = chart['planets'][planet]['drishti']
                if aspects:
                    print(f"\n{planet} aspects:")
                    for asp in aspects[:3]:  # Show top 3
                        print(f"  └─ {asp['planet']}: {asp['type']} ({asp['effect']})")
        
        # House details with Bhava Bala
        print("\n" + "=" * 80)
        print("4. HOUSE DETAILS WITH BHAVA BALA")
        print("=" * 80)
        print(f"{'House':<6} {'Sign':<10} {'Lord':<8} {'Planets':<20} {'Bhava Bala%':<12}")
        print("-" * 80)
        
        for house in chart['houses']:
            planets_str = ', '.join(house['planets']) if house['planets'] else '-'
            print(f"H{house['number']:<5} {house['sign']:<10} {house['lord']:<8} "
                  f"{planets_str:<20} {house.get('bhavabala', 0):<11}%")
        
        # RPTable - Final House Strengths
        print("\n" + "=" * 80)
        print("5. RPTABLE - FINAL HOUSE STRENGTHS (All factors combined)")
        print("=" * 80)
        print(f"{'H':<3} {'Sign':<10} {'Lord':<8} {'Planets':<18} {'Score':<6} {'Category':<12} {'Breakdown'}")
        print("-" * 80)
        
        # Sort by score
        sorted_houses = sorted(chart['rptable'].items(), key=lambda x: x[1]['score'], reverse=True)
        
        for hnum, data in sorted_houses:
            planets_str = ', '.join(data['planets'])[:15] if data['planets'] else '-'
            breakdown = f"B:{data['bhavabala']} L:{data['lord_strength']} P:{data['planet_strength']}"
            print(f"H{hnum:<2} {data['sign']:<10} {data['lord']:<8} {planets_str:<18} "
                  f"{data['score']:<5}% {data['category']:<12} {breakdown}")
        
        # Summary Statistics
        print("\n" + "=" * 80)
        print("6. SUMMARY STATISTICS")
        print("=" * 80)
        
        scores = [data['score'] for data in chart['rptable'].values()]
        avg_score = sum(scores) / len(scores)
        max_house = max(chart['rptable'].items(), key=lambda x: x[1]['score'])
        min_house = min(chart['rptable'].items(), key=lambda x: x[1]['score'])
        
        print(f"\n📊 Average House Strength: {avg_score:.1f}%")
        print(f"📈 Strongest House: H{max_house[0]} ({max_house[1]['sign']}) - {max_house[1]['score']}%")
        print(f"📉 Weakest House: H{min_house[0]} ({min_house[1]['sign']}) - {min_house[1]['score']}%")
        
        # House classification counts
        categories = {}
        for data in chart['rptable'].values():
            categories[data['category']] = categories.get(data['category'], 0) + 1
        
        print("\n📊 House Strength Distribution:")
        for cat in ['EXCELLENT', 'STRONG', 'AVERAGE', 'WEAK', 'VERY WEAK']:
            if cat in categories:
                print(f"  {cat}: {categories[cat]} houses")
        
        print("\n" + "=" * 80)
    
    def save_complete_report(self, chart, filename=None):
        """Save complete report to file"""
        if not filename:
            filename = f"{chart['name']}_Complete_D1_Report.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("COMPLETE VEDIC D1 CHART REPORT\n")
            f.write(f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M')}\n")
            f.write("=" * 80 + "\n\n")
            
            f.write(f"NAME: {chart['name']}\n")
            f.write(f"BIRTH: {chart['date']} at {chart['time']} | {chart['place']}\n")
            f.write(f"LAGNA: {chart['ascendant_sign']} {chart['ascendant_degree']:.2f}°\n")
            f.write(f"AYANAMSA: {chart['ayanamsa']:.4f}° (Lahiri)\n\n")
            
            f.write("=" * 80 + "\n")
            f.write("RPTABLE - FINAL HOUSE STRENGTHS\n")
            f.write("=" * 80 + "\n")
            f.write(f"{'House':<6} {'Sign':<10} {'Lord':<8} {'Score':<8} {'Category':<12} {'Breakdown'}\n")
            f.write("-" * 80 + "\n")
            
            for hnum in range(1, 13):
                if hnum in chart['rptable']:
                    data = chart['rptable'][hnum]
                    breakdown = f"B:{data['bhavabala']} L:{data['lord_strength']} A:{data['ashtakavarga']}"
                    f.write(f"H{hnum:<5} {data['sign']:<10} {data['lord']:<8} "
                           f"{data['score']:<7}% {data['category']:<12} {breakdown}\n")
            
            f.write("\n" + "=" * 80 + "\n")
            f.write("DETAILED PLANETARY DATA\n")
            f.write("=" * 80 + "\n")
            
            for planet in self.planet_order:
                if planet in chart['planets'] and 'error' not in chart['planets'][planet]:
                    p = chart['planets'][planet]
                    f.write(f"\n{planet}:\n")
                    f.write(f"  Sign: {p['sign']} {p['degree_str']}\n")
                    f.write(f"  Nakshatra: {p['nakshatra']} Pada {p.get('pada', 1)}\n")
                    f.write(f"  House: {p.get('house', '?')}\n")
                    f.write(f"  Retrograde: {'Yes' if p.get('retrograde') else 'No'}\n")
                    if 'shadbala' in p:
                        f.write(f"  Shadbala: {p['shadbala']['percentage']}%\n")
        
        print(f"\n✅ Complete report saved to: {filename}")

def main():
    print("\n" + "=" * 70)
    print("PROFESSIONAL VEDIC D1 CHART CALCULATOR")
    print("Complete RPTable with Ashtakavarga, Shadbala, Bhavabala")
    print("=" * 70)
    
    calc = ProfessionalVedicChart()
    
    while True:
        print("\n" + "-" * 50)
        name = input("Enter name: ").strip() or "Unknown"
        
        # Get date
        while True:
            date_str = input("Enter date (DD-MM-YYYY): ").strip()
            try:
                day, month, year = map(int, date_str.split('-'))
                if 1 <= day <= 31 and 1 <= month <= 12 and 1900 <= year <= 2100:
                    break
                else:
                    print("Invalid date range")
            except:
                print("Use format: DD-MM-YYYY (e.g., 15-08-1947)")
        
        # Get time
        while True:
            time_str = input("Enter time (HH:MM, 24-hour): ").strip()
            try:
                hour, minute = map(int, time_str.split(':'))
                if 0 <= hour <= 23 and 0 <= minute <= 59:
                    break
                else:
                    print("Invalid time range")
            except:
                print("Use format: HH:MM (e.g., 14:30)")
        
        place = input("Enter place (city): ").strip() or "Ahmedabad"
        
        # Calculate
        chart = calc.calculate_chart(name, date_str, time_str, place)
        
        if chart:
            calc.display_complete_report(chart)
            
            # Save option
            save = input("\nSave complete report to file? (y/n): ").lower().strip()
            if save == 'y':
                calc.save_complete_report(chart)
        
        again = input("\nCalculate another chart? (y/n): ").lower().strip()
        if again != 'y':
            print("\n🙏 Namaskar! Thank you for using Professional Vedic Calculator.")
            break

if __name__ == "__main__":
    main()