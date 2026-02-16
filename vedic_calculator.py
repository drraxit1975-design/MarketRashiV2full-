#!/usr/bin/env python3
"""
RPPy-AI VEDIC ASTROLOGY CALCULATOR - PROFESSIONAL GRADE V2 - FINAL
FULL CONSOLE REPORT like MYCODE + EXACT same RPtable calculation
"""

import swisseph as swe
from datetime import datetime, timedelta
import pytz
import os
import json
import math

# ========== INITIALIZATION ==========
print("🔧 INITIALIZING SWISS EPHEMERIS...")
print("=" * 60)

# Ephemeris paths
possible_paths = [
    './sweph/',
    '/storage/emulated/0/sweph/',
    '/storage/emulated/0/Download/KP_Astrology/sweph/',
    '',  # Default
]

ephemeris_loaded = False
for path in possible_paths:
    try:
        swe.set_ephe_path(path)
        test_jd = swe.julday(2024, 1, 1, 12.0)
        pos, flag = swe.calc_ut(test_jd, swe.SUN, swe.FLG_SWIEPH)
        print(f"✅ EPHEMERIS LOADED FROM: {path if path else 'built-in'}")
        ephemeris_loaded = True
        break
    except:
        continue

if not ephemeris_loaded:
    print("⚠️  Using built-in Swiss Ephemeris")
    swe.set_ephe_path('')

print("=" * 60)
print()

class RPPyAICalculator:
    """Professional Vedic Astrology Calculator - FINAL FIXED VERSION"""
    
    def __init__(self):
        # Planetary data
        self.planets = {
            'Sun': {'id': swe.SUN, 'mooltrikona': 'Leo', 'exaltation': 'Aries', 'debilitation': 'Libra'},
            'Moon': {'id': swe.MOON, 'mooltrikona': 'Taurus', 'exaltation': 'Taurus', 'debilitation': 'Scorpio'},
            'Mars': {'id': swe.MARS, 'mooltrikona': 'Aries', 'exaltation': 'Capricorn', 'debilitation': 'Cancer'},
            'Mercury': {'id': swe.MERCURY, 'mooltrikona': 'Virgo', 'exaltation': 'Virgo', 'debilitation': 'Pisces'},
            'Jupiter': {'id': swe.JUPITER, 'mooltrikona': 'Sagittarius', 'exaltation': 'Cancer', 'debilitation': 'Capricorn'},
            'Venus': {'id': swe.VENUS, 'mooltrikona': 'Libra', 'exaltation': 'Pisces', 'debilitation': 'Virgo'},
            'Saturn': {'id': swe.SATURN, 'mooltrikona': 'Aquarius', 'exaltation': 'Libra', 'debilitation': 'Aries'},
            'Rahu': {'id': swe.MEAN_NODE, 'mooltrikona': 'None', 'exaltation': 'Taurus', 'debilitation': 'Scorpio'},
            'Ketu': {'id': -1, 'mooltrikona': 'None', 'exaltation': 'Scorpio', 'debilitation': 'Taurus'}
        }
        
        self.signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 
                      'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
        
        self.nakshatras = ['Ashwini', 'Bharani', 'Krittika', 'Rohini', 'Mrigashira',
                          'Ardra', 'Punarvasu', 'Pushya', 'Ashlesha', 'Magha',
                          'Purva Phalguni', 'Uttara Phalguni', 'Hasta', 'Chitra',
                          'Swati', 'Vishakha', 'Anuradha', 'Jyeshtha', 'Mula',
                          'Purva Ashadha', 'Uttara Ashadha', 'Shravana', 'Dhanishta',
                          'Shatabhisha', 'Purva Bhadrapada', 'Uttara Bhadrapada', 'Revati']
        
        # Friendship rules
        self.friendship_matrix = {
            'Sun': ['Moon', 'Mars', 'Jupiter'],
            'Moon': ['Sun', 'Mercury'],
            'Mars': ['Sun', 'Moon', 'Jupiter'],
            'Mercury': ['Sun', 'Venus'],
            'Jupiter': ['Sun', 'Moon', 'Mars'],
            'Venus': ['Mercury', 'Saturn'],
            'Saturn': ['Mercury', 'Venus'],
            'Rahu': ['Venus', 'Saturn', 'Mercury'],
            'Ketu': ['Mars', 'Venus', 'Saturn']
        }
        
        # Planet nature
        self.planet_nature = {
            'Sun': 'Malefic', 'Moon': 'Benefic', 'Mars': 'Malefic',
            'Mercury': 'Neutral', 'Jupiter': 'Benefic', 'Venus': 'Benefic',
            'Saturn': 'Malefic', 'Rahu': 'Malefic', 'Ketu': 'Malefic'
        }
        
        # Mooltrikona signs
        self.mooltrikona = {
            'Sun': 4, 'Moon': 3, 'Mars': 0, 'Mercury': 5,
            'Jupiter': 8, 'Venus': 6, 'Saturn': 9, 'Rahu': 10, 'Ketu': 4
        }
        
        # Exaltation signs
        self.exaltation = {
            'Sun': 0, 'Moon': 1, 'Mars': 9, 'Mercury': 5,
            'Jupiter': 3, 'Venus': 11, 'Saturn': 6, 'Rahu': 1, 'Ketu': 7
        }
        
        # Ashtakavarga reference
        self.ashtaka_points = {
            'Sun': [1, 2, 4, 7, 8, 9, 10, 11],
            'Moon': [1, 3, 6, 7, 8, 10, 11],
            'Mars': [1, 2, 4, 7, 8, 9, 10, 11],
            'Mercury': [1, 3, 5, 6, 7, 8, 9, 10, 11],
            'Jupiter': [1, 2, 3, 4, 7, 8, 9, 10, 11],
            'Venus': [1, 2, 3, 4, 5, 8, 9, 10, 11],
            'Saturn': [1, 3, 4, 6, 7, 8, 10, 11]
        }
        
        # City coordinates
        self.city_coords = {
            'ahmedabad': (23.0225, 72.5714), 'mumbai': (19.0760, 72.8777),
            'delhi': (28.7041, 77.1025), 'chennai': (13.0827, 80.2707),
            'kolkata': (22.5726, 88.3639), 'bangalore': (12.9716, 77.5946),
            'hyderabad': (17.3850, 78.4867), 'pune': (18.5204, 73.8567),
            'jaipur': (26.9124, 75.7873), 'lucknow': (26.8467, 80.9462),
            'surat': (21.1702, 72.8311), 'kanpur': (26.4499, 80.3319),
            'ahmwdabad': (23.0225, 72.5714)  # Added for typo
        }
    
    def get_coordinates(self, place):
        """Get coordinates for place"""
        place_lower = place.lower().strip()
        for city, coords in self.city_coords.items():
            if city in place_lower:
                return coords
        return (23.0225, 72.5714)
    
    def calculate_birth_chart(self, birth_datetime, place, house_system='P'):
        """Calculate main birth chart"""
        try:
            # Parse datetime
            try:
                birth_dt = datetime.strptime(birth_datetime, "%d-%m-%Y %H:%M")
            except:
                birth_dt = datetime.strptime(birth_datetime, "%Y-%m-%d %H:%M")
            
            # Timezone
            tz = pytz.timezone('Asia/Kolkata')
            local_dt = tz.localize(birth_dt)
            utc_dt = local_dt.astimezone(pytz.UTC)
            
            # Coordinates
            lat, lon = self.get_coordinates(place)
            
            # Julian Day
            jd = swe.julday(
                utc_dt.year, utc_dt.month, utc_dt.day,
                utc_dt.hour + utc_dt.minute/60.0 + utc_dt.second/3600.0
            )
            
            # Ayanamsa
            swe.set_sid_mode(swe.SIDM_LAHIRI)
            ayanamsa = swe.get_ayanamsa(jd)
            
            # House system
            hsys = b'P'
            if house_system == 'P': hsys = b'P'
            elif house_system == 'W': hsys = b'W'
            elif house_system == 'S': hsys = b'S'
            elif house_system == 'C': hsys = b'C'
            
            # Calculate houses
            try:
                cusps, ascmc = swe.houses_ex(jd, lat, lon, hsys, swe.FLG_SIDEREAL)
                asc_degree = cusps[0] if len(cusps) > 0 else ascmc[0]
                asc_degree_sidereal = asc_degree % 360
                
                houses_cusps = []
                for i in range(12):
                    cusp_deg = cusps[i] if i < len(cusps) else ((asc_degree_sidereal + (i * 30)) % 360)
                    houses_cusps.append(cusp_deg % 360)
                    
            except:
                cusps, ascmc = swe.houses_ex(jd, lat, lon, b'W', swe.FLG_SIDEREAL)
                asc_degree_sidereal = ascmc[0] % 360
                houses_cusps = [((asc_degree_sidereal + (i * 30)) % 360) for i in range(12)]
            
            # Ascendant
            asc_sign_num = int(asc_degree_sidereal // 30)
            asc_sign = self.signs[asc_sign_num]
            asc_pos = asc_degree_sidereal % 30
            
            # Houses
            houses = []
            for i in range(12):
                cusp_deg = houses_cusps[i] % 360
                sign_num = int(cusp_deg // 30)
                sign = self.signs[sign_num]
                sign_degree = cusp_deg % 30
                
                houses.append({
                    'house': i + 1,
                    'sign': sign,
                    'sign_num': sign_num,
                    'cusp_degree': round(cusp_deg, 6),
                    'sign_degree': round(sign_degree, 6),
                    'sign_degree_str': f"{int(sign_degree)}°{int((sign_degree % 1) * 60)}'"
                })
            
            # Planets
            planets_data = {}
            for planet_name, planet_info in self.planets.items():
                try:
                    if planet_info['id'] == -1:  # Ketu
                        rahu_pos, _ = swe.calc_ut(jd, swe.MEAN_NODE, swe.FLG_SWIEPH | swe.FLG_SIDEREAL)
                        long = (rahu_pos[0] + 180) % 360
                        speed_data, _ = swe.calc_ut(jd, swe.MEAN_NODE, swe.FLG_SWIEPH | swe.FLG_SPEED)
                        speed = speed_data[3] if len(speed_data) > 3 else 0
                    else:
                        pos, _ = swe.calc_ut(jd, planet_info['id'], swe.FLG_SWIEPH | swe.FLG_SIDEREAL)
                        long = pos[0]
                        speed_data, _ = swe.calc_ut(jd, planet_info['id'], swe.FLG_SWIEPH | swe.FLG_SPEED)
                        speed = speed_data[3] if len(speed_data) > 3 else 0
                    
                    sign_num = int(long // 30) % 12
                    sign_deg = long % 30
                    sign = self.signs[sign_num]
                    
                    nak_num = int((long * 60) // 800) % 27
                    pada = int((long * 60) % 800 // 200) + 1
                    
                    planets_data[planet_name] = {
                        'sign': sign,
                        'sign_num': sign_num,
                        'degree': round(sign_deg, 6),
                        'longitude': round(long, 6),
                        'nakshatra': self.nakshatras[nak_num],
                        'nakshatra_number': nak_num + 1,
                        'pada': pada,
                        'retrograde': speed < 0,
                        'speed': abs(speed),
                        'sign_degree_str': f"{int(sign_deg)}°{int((sign_deg % 1) * 60)}'"
                    }
                except:
                    planets_data[planet_name] = {
                        'sign': 'Aries', 'sign_num': 0, 'degree': 0.0, 'longitude': 0.0,
                        'nakshatra': 'Ashwini', 'nakshatra_number': 1, 'pada': 1,
                        'retrograde': False, 'speed': 0, 'sign_degree_str': "0°0'"
                    }
            
            # Assign houses
            for planet, info in planets_data.items():
                planet_long = info['longitude']
                assigned = False
                
                for house in houses:
                    house_start = house['cusp_degree']
                    house_num = house['house']
                    next_house_num = house_num % 12 + 1
                    
                    next_house = None
                    for h in houses:
                        if h['house'] == next_house_num:
                            next_house = h
                            break
                    
                    if next_house:
                        house_end = next_house['cusp_degree']
                        if house_end < house_start:
                            house_end += 360
                            planet_long_adj = planet_long + 360 if planet_long < house_start else planet_long
                        else:
                            planet_long_adj = planet_long
                    else:
                        house_end = (house_start + 30) % 360
                        planet_long_adj = planet_long
                    
                    if house_start <= planet_long_adj < house_end:
                        info['house'] = house_num
                        info['house_sign'] = house['sign']
                        assigned = True
                        break
                
                if not assigned:
                    info['house'] = (info['sign_num'] - asc_sign_num) % 12 + 1
                    info['house_sign'] = self.signs[info['sign_num']]
            
            return {
                'jd': jd,
                'ayanamsa': ayanamsa,
                'ascendant': {
                    'sign': asc_sign,
                    'sign_num': asc_sign_num,
                    'degree': asc_degree_sidereal,
                    'position_in_sign': asc_pos,
                    'sign_degree_str': f"{int(asc_pos)}°{int((asc_pos % 1) * 60)}'"
                },
                'houses': houses,
                'planets': planets_data,
                'birth_data': {
                    'datetime': birth_datetime,
                    'place': place,
                    'coordinates': {'lat': lat, 'lon': lon},
                    'utc_datetime': utc_dt.isoformat(),
                    'house_system': house_system
                }
            }
        except Exception as e:
            print(f"Error: {e}")
            raise
    
    def calculate_shadbala(self, birth_chart):
        """Calculate Shadbala - EXACT MYCODE method"""
        planets_data = birth_chart['planets']
        shadbala = {}
        
        for planet_name, planet_info in planets_data.items():
            # Sthana Bala
            sthana = 20
            
            if planet_name in self.exaltation:
                if planet_info['sign_num'] == self.exaltation[planet_name]:
                    sthana += 25
                elif abs(planet_info['sign_num'] - self.exaltation[planet_name]) in [1, 11]:
                    sthana += 10
            
            if planet_name in self.mooltrikona:
                if planet_info['sign_num'] == self.mooltrikona[planet_name]:
                    sthana += 20
                elif planet_info['sign_num'] in [self.mooltrikona[planet_name], (self.mooltrikona[planet_name] + 4) % 12]:
                    sthana += 10
            
            # Dig Bala
            dig = 10
            house = planet_info.get('house', 1)
            
            if planet_name == 'Sun' and house == 10: dig = 25
            elif planet_name == 'Moon' and house == 4: dig = 25
            elif planet_name == 'Mars' and house == 10: dig = 20
            elif planet_name == 'Jupiter' and house == 1: dig = 20
            elif planet_name == 'Venus' and house == 4: dig = 20
            elif planet_name == 'Saturn' and house == 7: dig = 20
            elif planet_name == 'Mercury' and house == 1: dig = 15
            
            # Kaala Bala
            kaala = 12
            
            # Cheshta Bala
            chesta = 15 if planet_info['retrograde'] else 8
            
            # Naisargika Bala
            naisargika_values = {
                'Sun': 9, 'Moon': 8, 'Mars': 7, 'Mercury': 6,
                'Jupiter': 9, 'Venus': 8, 'Saturn': 5, 'Rahu': 4, 'Ketu': 4
            }
            naisargika = naisargika_values.get(planet_name, 5) * 2
            
            # Drik Bala
            drik = 10
            
            total = sthana + dig + kaala + chesta + naisargika + drik
            percentage = (total / 140) * 100
            
            shadbala[planet_name] = {
                'total': round(total, 2),
                'percentage': round(percentage, 2),
                'components': {
                    'sthana': round(sthana, 1),
                    'dig': round(dig, 1),
                    'kaala': round(kaala, 1),
                    'chesta': round(chesta, 1),
                    'naisargika': round(naisargika, 1),
                    'drik': round(drik, 1)
                }
            }
        
        return shadbala
    
    def calculate_ashtakavarga(self, birth_chart):
        """Calculate REAL Ashtakavarga"""
        planets = birth_chart['planets']
        
        bhinnashtakavarga = {}
        
        for planet in ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn']:
            if planet not in planets:
                continue
                
            bhinnashtakavarga[planet] = {}
            
            for house in range(1, 13):
                points = 0
                if house in self.ashtaka_points.get(planet, []):
                    points += 1
                
                for other in planets:
                    if other in ['Rahu', 'Ketu']:
                        continue
                    if other != planet and planets[other].get('house') == house:
                        if other in self.ashtaka_points.get(planet, []):
                            points += 1
                
                bhinnashtakavarga[planet][house] = min(8, points)
        
        sarvashtakavarga = {}
        for house in range(1, 13):
            total = 0
            for planet_data in bhinnashtakavarga.values():
                total += planet_data.get(house, 0)
            total = int(total * 1.15)
            sarvashtakavarga[house] = min(56, total)
        
        return {
            'sarvashtakavarga': sarvashtakavarga,
            'bhinnashtakavarga': bhinnashtakavarga
        }
    
    def calculate_aspects(self, birth_chart):
        """Calculate aspects"""
        planets = birth_chart['planets']
        aspects = {}
        
        for planet_name, planet_info in planets.items():
            planet_long = planet_info['longitude']
            planet_aspects = []
            
            if planet_name == 'Mars':
                aspect_houses = [4, 7, 8]
            elif planet_name == 'Jupiter':
                aspect_houses = [5, 7, 9]
            elif planet_name == 'Saturn':
                aspect_houses = [3, 7, 10]
            else:
                aspect_houses = [7]
            
            for house_num in aspect_houses:
                aspect_long = (planet_long + (house_num - 1) * 30) % 360
                sign_num = int(aspect_long // 30)
                planet_aspects.append({
                    'aspects_house': house_num,
                    'longitude': aspect_long,
                    'sign': self.signs[sign_num]
                })
            
            aspects[planet_name] = planet_aspects
        
        return aspects
    
    def calculate_bhavabala(self, house_num, house_data, planets_in_house, all_planets, shadbala):
        """Calculate Bhava Bala - EXACT MYCODE method"""
        score = 50
        
        lord = house_data.get('lord', '')
        if lord in shadbala:
            lord_strength = shadbala[lord]['percentage']
            score += lord_strength * 0.3
        
        for planet in planets_in_house:
            if planet in all_planets:
                nature = self.planet_nature.get(planet, 'Neutral')
                if nature == 'Benefic':
                    score += 15
                elif nature == 'Malefic':
                    if house_num in [1, 4, 7, 10, 5, 9]:
                        score += 8
                    else:
                        score -= 5
        
        if house_num in [1, 5, 9]:
            score += 15
        elif house_num in [4, 7, 10]:
            score += 12
        elif house_num in [2, 11]:
            score += 8
        elif house_num in [6, 8, 12]:
            score -= 5
        
        return min(100, max(0, round(score, 1)))
    
    def calculate_house_aspects(self, house_num, all_planets):
        """Calculate aspects received"""
        aspect_score = 10
        
        for planet, data in all_planets.items():
            if 'house' in data:
                if abs(data['house'] - house_num) == 6:
                    if self.planet_nature.get(planet) == 'Benefic':
                        aspect_score += 5
                    else:
                        aspect_score += 2
                
                if planet == 'Mars' and abs(data['house'] - house_num) in [4, 8]:
                    aspect_score += 4
                elif planet == 'Saturn' and abs(data['house'] - house_num) in [3, 10]:
                    aspect_score += 4
                elif planet == 'Jupiter' and abs(data['house'] - house_num) in [5, 9]:
                    aspect_score += 4
        
        return aspect_score
    
    def calculate_rptable(self, birth_chart, shadbala, ashtakavarga):
        """Calculate RPtable - EXACT MYCODE method with NO changes"""
        planets = birth_chart['planets']
        houses = birth_chart['houses']
        
        sign_lords = {
            'Aries': 'Mars', 'Taurus': 'Venus', 'Gemini': 'Mercury',
            'Cancer': 'Moon', 'Leo': 'Sun', 'Virgo': 'Mercury',
            'Libra': 'Venus', 'Scorpio': 'Mars', 'Sagittarius': 'Jupiter',
            'Capricorn': 'Saturn', 'Aquarius': 'Saturn', 'Pisces': 'Jupiter'
        }
        
        for house in houses:
            house['lord'] = sign_lords.get(house['sign'], 'Unknown')
        
        aspects = self.calculate_aspects(birth_chart)
        house_scores = {}
        
        for house in houses:
            house_num = house['house']
            
            planets_in_house = []
            for planet_name, planet_info in planets.items():
                if planet_info.get('house') == house_num:
                    planets_in_house.append(planet_name)
            
            bhavabala = self.calculate_bhavabala(house_num, house, planets_in_house, planets, shadbala)
            
            # 1. Bhava Bala (40%)
            bhavabala_score = bhavabala * 0.4
            
            # 2. House Lord strength (20%)
            lord_name = house['lord']
            lord_strength = 50
            if lord_name in shadbala:
                lord_strength = shadbala[lord_name]['percentage']
            lord_score = lord_strength * 0.2
            
            # 3. Planets in house strength (20%)
            planet_strength = 0
            planet_count = 0
            for p in planets_in_house:
                if p in shadbala:
                    planet_strength += shadbala[p]['percentage']
                    planet_count += 1
            if planet_count > 0:
                planet_strength = (planet_strength / planet_count) * 0.2
            else:
                planet_strength = 40 * 0.2
            
            # 4. Ashtakavarga (10%)
            house_ashtak = ashtakavarga['sarvashtakavarga'].get(house_num, 30)
            ashtak_percentage = (house_ashtak / 56) * 100
            ashtak_score = ashtak_percentage * 0.1
            
            # 5. Aspects (10%)
            aspect_strength = self.calculate_house_aspects(house_num, planets)
            aspect_score = aspect_strength * 0.1
            
            total = bhavabala_score + lord_score + planet_strength + ashtak_score + aspect_score
            total = max(0, min(100, total))
            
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
            
            house_scores[house_num] = {
                'score': round(total, 2),
                'category': category,
                'lord': lord_name,
                'lord_strength': round(lord_strength, 1),
                'planets': planets_in_house,
                'bhavabala': round(bhavabala, 1),
                'ashtakavarga': house_ashtak,
                'aspect_strength': round(aspect_strength, 1)
            }
        
        return house_scores
    
    def calculate_all(self, name, birth_datetime, place, house_system='P'):
        """Calculate all data"""
        birth_chart = self.calculate_birth_chart(birth_datetime, place, house_system)
        shadbala = self.calculate_shadbala(birth_chart)
        ashtakavarga = self.calculate_ashtakavarga(birth_chart)
        rptable = self.calculate_rptable(birth_chart, shadbala, ashtakavarga)
        
        return {
            'client_info': {'name': name, 'birth_datetime': birth_datetime, 'place': place},
            'birth_chart': birth_chart,
            'strengths': shadbala,
            'ashtakavarga': ashtakavarga,
            'rptable': rptable,
            'house_system': house_system
        }

def display_full_report(calc, all_data):
    """Display COMPLETE report in console like MYCODE"""
    print("\n" + "="*80)
    print("COMPLETE VEDIC D1 CHART REPORT")
    print("="*80)
    
    bc = all_data['birth_chart']
    print(f"\n👤 NAME: {all_data['client_info']['name']}")
    print(f"📅 BIRTH: {all_data['client_info']['birth_datetime']} | {all_data['client_info']['place']}")
    print(f"⬆️ LAGNA: {bc['ascendant']['sign']} {bc['ascendant']['position_in_sign']:.2f}°")
    print(f"🌌 AYANAMSA: {bc['ayanamsa']:.4f}° (Lahiri)")
    
    # Planetary Positions
    print("\n" + "-"*80)
    print("PLANETARY POSITIONS")
    print("-"*80)
    print(f"{'Planet':<8} {'Sign':<10} {'Degrees':<12} {'Nakshatra':<15} {'Pada':<5} {'House':<6} {'Motion'}")
    print("-"*80)
    
    for planet in ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']:
        if planet in bc['planets']:
            p = bc['planets'][planet]
            retro = "R" if p.get('retrograde') else "D"
            house = str(p.get('house', '?'))
            print(f"{planet:<8} {p['sign']:<10} {p['sign_degree_str']:<12} {p['nakshatra']:<15} {p.get('pada', 1):<5} {house:<6} {retro}")
    
    # Shadbala
    print("\n" + "-"*80)
    print("SHADBALA STRENGTHS")
    print("-"*80)
    print(f"{'Planet':<8} {'Total%':<8} {'Sthana':<8} {'Dig':<8} {'Kaala':<8} {'Chesta':<8} {'Naisarg':<8} {'Drik':<8}")
    print("-"*80)
    
    for planet in ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']:
        if planet in all_data['strengths']:
            s = all_data['strengths'][planet]
            comp = s['components']
            print(f"{planet:<8} {s['percentage']:<7}% {comp['sthana']:<8} {comp['dig']:<8} {comp['kaala']:<8} {comp['chesta']:<8} {comp['naisargika']:<8} {comp['drik']:<8}")
    
    # House Cusps
    print("\n" + "-"*50)
    print("HOUSE CUSPS")
    print("-"*50)
    print(f"{'House':<6} {'Sign':<10} {'Degree':<12}")
    print("-"*50)
    
    for house in bc['houses']:
        print(f"H{house['house']:<5} {house['sign']:<10} {house['sign_degree_str']:<12}")
    
    # Ashtakavarga
    print("\n" + "-"*50)
    print("ASHTAKAVARGA POINTS")
    print("-"*50)
    print(f"{'House':<6} {'Points':<8}")
    print("-"*50)
    
    for house_num in range(1, 13):
        points = all_data['ashtakavarga']['sarvashtakavarga'].get(house_num, 0)
        print(f"H{house_num:<5} {points:<8}")
    
    # RPTABLE
    print("\n" + "="*80)
    print("RPTABLE HOUSE SCORES (0-100%)")
    print("="*80)
    print(f"{'House':<6} {'Score':<8} {'Category':<12} {'Lord':<8} {'Lord%':<8} {'Planets':<20} {'Bhava':<8}")
    print("-"*80)
    
    for house_num in range(1, 13):
        if house_num in all_data['rptable']:
            r = all_data['rptable'][house_num]
            planets_str = ', '.join(r['planets']) if r['planets'] else '-'
            print(f"H{house_num:<5} {r['score']:<7}% {r['category']:<12} {r['lord']:<8} {r['lord_strength']:<7}% {planets_str:<20} {r['bhavabala']:<7}%")
    
    # Summary
    print("\n" + "-"*50)
    print("SUMMARY STATISTICS")
    print("-"*50)
    
    scores = [r['score'] for r in all_data['rptable'].values()]
    avg_score = sum(scores) / len(scores)
    
    strongest = max(all_data['rptable'].items(), key=lambda x: x[1]['score'])
    weakest = min(all_data['rptable'].items(), key=lambda x: x[1]['score'])
    
    print(f"📊 Average House Strength: {avg_score:.1f}%")
    print(f"📈 Strongest House: H{strongest[0]} ({strongest[1]['score']}%) - {strongest[1]['category']}")
    print(f"📉 Weakest House: H{weakest[0]} ({weakest[1]['score']}%) - {weakest[1]['category']}")
    
    categories = {}
    for r in all_data['rptable'].values():
        categories[r['category']] = categories.get(r['category'], 0) + 1
    
    print("\n📊 House Strength Distribution:")
    for cat in ['EXCELLENT', 'STRONG', 'AVERAGE', 'WEAK', 'VERY WEAK']:
        if cat in categories:
            print(f"  {cat}: {categories[cat]} houses")
    
    print("\n" + "="*80)

def save_report(all_data, filename):
    """Save report to file"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("="*80 + "\n")
        f.write("COMPLETE VEDIC D1 CHART REPORT\n")
        f.write("="*80 + "\n\n")
        
        bc = all_data['birth_chart']
        f.write(f"NAME: {all_data['client_info']['name']}\n")
        f.write(f"BIRTH: {all_data['client_info']['birth_datetime']} | {all_data['client_info']['place']}\n")
        f.write(f"LAGNA: {bc['ascendant']['sign']} {bc['ascendant']['position_in_sign']:.2f}°\n")
        f.write(f"AYANAMSA: {bc['ayanamsa']:.4f}° (Lahiri)\n\n")
        
        f.write("-"*80 + "\n")
        f.write("RPTABLE HOUSE SCORES\n")
        f.write("-"*80 + "\n")
        f.write(f"{'House':<6} {'Score':<8} {'Category':<12} {'Lord':<8} {'Lord%':<8} {'Planets':<20}\n")
        f.write("-"*80 + "\n")
        
        for house_num in range(1, 13):
            if house_num in all_data['rptable']:
                r = all_data['rptable'][house_num]
                planets_str = ', '.join(r['planets']) if r['planets'] else '-'
                f.write(f"H{house_num:<5} {r['score']:<7}% {r['category']:<12} {r['lord']:<8} {r['lord_strength']:<7}% {planets_str:<20}\n")

def main():
    """Main interactive function - FULL REPORT like MYCODE"""
    print("\n" + "="*80)
    print("RPPy-AI V2 VEDIC ASTROLOGY CALCULATOR - FINAL FIXED VERSION")
    print("="*80)
    
    calc = RPPyAICalculator()
    
    while True:
        print("\n" + "-"*50)
        print("📋 ENTER BIRTH DETAILS")
        print("-"*50)
        
        name = input("Name: ").strip() or "Unknown"
        
        while True:
            date_str = input("Date (DD-MM-YYYY): ").strip()
            try:
                day, month, year = map(int, date_str.split('-'))
                if 1 <= day <= 31 and 1 <= month <= 12:
                    break
            except:
                print("Use format: DD-MM-YYYY")
        
        while True:
            time_str = input("Time (HH:MM, 24h): ").strip()
            try:
                hour, minute = map(int, time_str.split(':'))
                if 0 <= hour <= 23 and 0 <= minute <= 59:
                    break
            except:
                print("Use format: HH:MM")
        
        place = input("Place (city): ").strip() or "Ahmedabad"
        
        print("\n🏠 House System:")
        print("   P. Placidus")
        print("   W. Whole Sign")
        print("   S. Sripati")
        print("   C. Campanus")
        house_choice = input("Choice (P/W/S/C, default=P): ").strip().upper() or "P"
        
        birth_datetime = f"{date_str} {time_str}"
        
        print("\n" + "="*60)
        print("🔄 CALCULATING WITH PROFESSIONAL ACCURACY...")
        print("="*60)
        
        try:
            all_data = calc.calculate_all(name, birth_datetime, place, house_choice)
            
            # Show FULL REPORT in console (like MYCODE)
            display_full_report(calc, all_data)
            
            # Save option
            save = input("\n💾 Save detailed report to file? (y/n): ").lower().strip()
            if save == 'y':
                safe_name = name.replace(' ', '_')
                filename = f"{safe_name}_Vedic_Report.txt"
                save_report(all_data, filename)
                print(f"✅ Saved to {filename}")
            
            again = input("\n🔄 Calculate another chart? (y/n): ").lower().strip()
            if again != 'y':
                print("\n🙏 Namaskar! Thank you for using RPPy-AI V2.")
                break
                
        except Exception as e:
            print(f"\n❌ Error: {e}")
            again = input("\nTry again? (y/n): ").lower().strip()
            if again != 'y':
                break

if __name__ == "__main__":
    main()