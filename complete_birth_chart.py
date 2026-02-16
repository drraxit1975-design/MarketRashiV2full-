"""
COMPLETE BIRTH CHART REPORT - SINGLE PERSON FULL ANALYSIS
APK Ready - Standalone module, NO CHANGES to existing code
FIXED: Corrected data structure access for vedic_calculator.py
"""

import os
import sys
from datetime import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.utils import platform
from kivy.graphics import Color, Rectangle

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vedic_calculator import RPPyAICalculator

# ============================================
# NAKSHATRA COMPLETE DATA
# ============================================
NAKSHATRA_DATA = {
    'Ashwini': {
        'lord': 'Ketu', 'deity': 'Ashwini Kumaras', 'gana': 'Deva', 
        'yoni': 'Horse', 'symbol': 'Horse head', 'element': 'Earth',
        'gender': 'Male', 'nadi': 'Aadi', 'quality': 'Rajas'
    },
    'Bharani': {
        'lord': 'Venus', 'deity': 'Yama', 'gana': 'Manushya',
        'yoni': 'Elephant', 'symbol': 'Yoni', 'element': 'Earth',
        'gender': 'Female', 'nadi': 'Madhya', 'quality': 'Rajas'
    },
    'Krittika': {
        'lord': 'Sun', 'deity': 'Agni', 'gana': 'Rakshasa',
        'yoni': 'Sheep', 'symbol': 'Razor', 'element': 'Fire',
        'gender': 'Female', 'nadi': 'Antya', 'quality': 'Rajas'
    },
    'Rohini': {
        'lord': 'Moon', 'deity': 'Brahma', 'gana': 'Manushya',
        'yoni': 'Serpent', 'symbol': 'Chariot', 'element': 'Earth',
        'gender': 'Female', 'nadi': 'Aadi', 'quality': 'Sattva'
    },
    'Mrigashira': {
        'lord': 'Mars', 'deity': 'Soma', 'gana': 'Deva',
        'yoni': 'Serpent', 'symbol': 'Deer head', 'element': 'Earth',
        'gender': 'Male', 'nadi': 'Madhya', 'quality': 'Sattva'
    },
    'Ardra': {
        'lord': 'Rahu', 'deity': 'Rudra', 'gana': 'Manushya',
        'yoni': 'Dog', 'symbol': 'Teardrop', 'element': 'Water',
        'gender': 'Female', 'nadi': 'Antya', 'quality': 'Tamas'
    },
    'Punarvasu': {
        'lord': 'Jupiter', 'deity': 'Aditi', 'gana': 'Deva',
        'yoni': 'Cat', 'symbol': 'Quiver', 'element': 'Water',
        'gender': 'Male', 'nadi': 'Aadi', 'quality': 'Sattva'
    },
    'Pushya': {
        'lord': 'Saturn', 'deity': 'Brihaspati', 'gana': 'Deva',
        'yoni': 'Sheep', 'symbol': 'Cow udder', 'element': 'Water',
        'gender': 'Male', 'nadi': 'Madhya', 'quality': 'Sattva'
    },
    'Ashlesha': {
        'lord': 'Mercury', 'deity': 'Nagas', 'gana': 'Rakshasa',
        'yoni': 'Cat', 'symbol': 'Serpent', 'element': 'Water',
        'gender': 'Female', 'nadi': 'Antya', 'quality': 'Tamas'
    },
    'Magha': {
        'lord': 'Ketu', 'deity': 'Pitris', 'gana': 'Rakshasa',
        'yoni': 'Rat', 'symbol': 'Throne', 'element': 'Fire',
        'gender': 'Female', 'nadi': 'Aadi', 'quality': 'Tamas'
    },
    'Purva Phalguni': {
        'lord': 'Venus', 'deity': 'Bhaga', 'gana': 'Manushya',
        'yoni': 'Rat', 'symbol': 'Couch', 'element': 'Fire',
        'gender': 'Female', 'nadi': 'Madhya', 'quality': 'Rajas'
    },
    'Uttara Phalguni': {
        'lord': 'Sun', 'deity': 'Aryaman', 'gana': 'Manushya',
        'yoni': 'Cow', 'symbol': 'Bed', 'element': 'Fire',
        'gender': 'Male', 'nadi': 'Antya', 'quality': 'Sattva'
    },
    'Hasta': {
        'lord': 'Moon', 'deity': 'Savitr', 'gana': 'Deva',
        'yoni': 'Buffalo', 'symbol': 'Hand', 'element': 'Fire',
        'gender': 'Male', 'nadi': 'Aadi', 'quality': 'Rajas'
    },
    'Chitra': {
        'lord': 'Mars', 'deity': 'Tvastar', 'gana': 'Rakshasa',
        'yoni': 'Tiger', 'symbol': 'Pearl', 'element': 'Fire',
        'gender': 'Female', 'nadi': 'Madhya', 'quality': 'Rajas'
    },
    'Swati': {
        'lord': 'Rahu', 'deity': 'Vayu', 'gana': 'Deva',
        'yoni': 'Buffalo', 'symbol': 'Coral', 'element': 'Air',
        'gender': 'Female', 'nadi': 'Antya', 'quality': 'Sattva'
    },
    'Vishakha': {
        'lord': 'Jupiter', 'deity': 'Indra-Agni', 'gana': 'Rakshasa',
        'yoni': 'Tiger', 'symbol': 'Potter wheel', 'element': 'Air',
        'gender': 'Female', 'nadi': 'Aadi', 'quality': 'Rajas'
    },
    'Anuradha': {
        'lord': 'Saturn', 'deity': 'Mitra', 'gana': 'Deva',
        'yoni': 'Hare', 'symbol': 'Lotus', 'element': 'Air',
        'gender': 'Male', 'nadi': 'Madhya', 'quality': 'Sattva'
    },
    'Jyeshtha': {
        'lord': 'Mercury', 'deity': 'Indra', 'gana': 'Rakshasa',
        'yoni': 'Hare', 'symbol': 'Earring', 'element': 'Air',
        'gender': 'Female', 'nadi': 'Antya', 'quality': 'Tamas'
    },
    'Mula': {
        'lord': 'Ketu', 'deity': 'Nirriti', 'gana': 'Rakshasa',
        'yoni': 'Dog', 'symbol': 'Bunch of roots', 'element': 'Water',
        'gender': 'Male', 'nadi': 'Aadi', 'quality': 'Tamas'
    },
    'Purva Ashadha': {
        'lord': 'Venus', 'deity': 'Apah', 'gana': 'Manushya',
        'yoni': 'Monkey', 'symbol': 'Elephant tusk', 'element': 'Water',
        'gender': 'Male', 'nadi': 'Madhya', 'quality': 'Rajas'
    },
    'Uttara Ashadha': {
        'lord': 'Sun', 'deity': 'Vishvadevas', 'gana': 'Manushya',
        'yoni': 'Mongoose', 'symbol': 'Bed plank', 'element': 'Water',
        'gender': 'Male', 'nadi': 'Antya', 'quality': 'Sattva'
    },
    'Shravana': {
        'lord': 'Moon', 'deity': 'Vishnu', 'gana': 'Deva',
        'yoni': 'Monkey', 'symbol': 'Ear', 'element': 'Earth',
        'gender': 'Male', 'nadi': 'Aadi', 'quality': 'Sattva'
    },
    'Dhanishta': {
        'lord': 'Mars', 'deity': 'Vasus', 'gana': 'Rakshasa',
        'yoni': 'Lion', 'symbol': 'Drum', 'element': 'Earth',
        'gender': 'Female', 'nadi': 'Madhya', 'quality': 'Rajas'
    },
    'Shatabhisha': {
        'lord': 'Rahu', 'deity': 'Varuna', 'gana': 'Rakshasa',
        'yoni': 'Horse', 'symbol': 'Circle', 'element': 'Air',
        'gender': 'Female', 'nadi': 'Antya', 'quality': 'Tamas'
    },
    'Purva Bhadrapada': {
        'lord': 'Jupiter', 'deity': 'Ajaikapada', 'gana': 'Manushya',
        'yoni': 'Lion', 'symbol': 'Sword', 'element': 'Air',
        'gender': 'Male', 'nadi': 'Aadi', 'quality': 'Rajas'
    },
    'Uttara Bhadrapada': {
        'lord': 'Saturn', 'deity': 'Ahirbudhnya', 'gana': 'Manushya',
        'yoni': 'Cow', 'symbol': 'Twins', 'element': 'Air',
        'gender': 'Male', 'nadi': 'Madhya', 'quality': 'Sattva'
    },
    'Revati': {
        'lord': 'Mercury', 'deity': 'Pushan', 'gana': 'Deva',
        'yoni': 'Elephant', 'symbol': 'Fish', 'element': 'Earth',
        'gender': 'Female', 'nadi': 'Antya', 'quality': 'Sattva'
    }
}

class CompleteBirthChartApp(App):
    """Complete Birth Chart Report - All 9 Sections + User Notes"""
    
    def build(self):
        Window.clearcolor = (0.95, 0.95, 0.95, 1)
        self.calculator = RPPyAICalculator()
        self.chart_data = None
        
        main = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Title
        title = Label(
            text='📊 COMPLETE BIRTH CHART REPORT',
            size_hint_y=None, height=dp(60),
            font_size=sp(22), bold=True,
            color=(0.2, 0.4, 0.8, 1)
        )
        main.add_widget(title)
        
        # Scrollable Input + Results
        scroll = ScrollView(size_hint=(1, 0.9), bar_width=dp(10))
        content = BoxLayout(orientation='vertical', spacing=dp(15), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # ===== INPUT SECTION =====
        input_header = BoxLayout(size_hint_y=None, height=dp(40))
        with input_header.canvas.before:
            Color(0.2, 0.4, 0.8, 0.2)
            Rectangle(pos=input_header.pos, size=input_header.size)
        input_header.bind(pos=self._update_rect, size=self._update_rect)
        input_header.add_widget(Label(
            text='👤 PERSON DETAILS', bold=True,
            font_size=sp(18), color=(0,0,0.8,1)
        ))
        content.add_widget(input_header)
        
        # Input Grid
        input_grid = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(250), padding=dp(10))
        
        input_grid.add_widget(Label(text='Date (DD-MM-YYYY):', halign='right', size_hint_x=0.4))
        self.date_input = TextInput(
            text=datetime.now().strftime("%d-%m-%Y"),
            multiline=False, size_hint_x=0.6
        )
        input_grid.add_widget(self.date_input)
        
        input_grid.add_widget(Label(text='Time (HH:MM):', halign='right', size_hint_x=0.4))
        self.time_input = TextInput(
            text='09:15', multiline=False, size_hint_x=0.6
        )
        input_grid.add_widget(self.time_input)
        
        input_grid.add_widget(Label(text='Place:', halign='right', size_hint_x=0.4))
        self.place_input = TextInput(
            text='Mumbai', multiline=False, size_hint_x=0.6
        )
        input_grid.add_widget(self.place_input)
        
        input_grid.add_widget(Label(text='Name:', halign='right', size_hint_x=0.4))
        self.name_input = TextInput(
            text='Client', multiline=False, size_hint_x=0.6
        )
        input_grid.add_widget(self.name_input)
        
        input_grid.add_widget(Label(text='House System:', halign='right', size_hint_x=0.4))
        self.house_spinner = Spinner(
            text='Placidus',
            values=['Placidus', 'Whole Sign', 'Sripati', 'Campanus'],
            size_hint_x=0.6
        )
        input_grid.add_widget(self.house_spinner)
        
        content.add_widget(input_grid)
        
        # ===== USER NOTES SECTION =====
        notes_header = BoxLayout(size_hint_y=None, height=dp(40))
        with notes_header.canvas.before:
            Color(0.8, 0.4, 0.2, 0.2)
            Rectangle(pos=notes_header.pos, size=notes_header.size)
        notes_header.bind(pos=self._update_rect, size=self._update_rect)
        notes_header.add_widget(Label(
            text='📝 USER NOTES / COMMENTS', bold=True,
            font_size=sp(18), color=(0.8,0.4,0,1)
        ))
        content.add_widget(notes_header)
        
        self.notes_input = TextInput(
            hint_text='Enter AI prompts, interpretations, remarks, or any text here...',
            size_hint_y=None, height=dp(80),
            multiline=True
        )
        content.add_widget(self.notes_input)
        
        # ===== GENERATE BUTTON =====
        generate_btn = Button(
            text='🔮 GENERATE COMPLETE REPORT',
            size_hint_y=None, height=dp(60),
            background_color=(0.2, 0.6, 0.2, 1),
            color=(1,1,1,1), font_size=sp(20), bold=True
        )
        generate_btn.bind(on_press=self.generate_report)
        content.add_widget(generate_btn)
        
        # ===== RESULT DISPLAY =====
        result_header = BoxLayout(size_hint_y=None, height=dp(40))
        with result_header.canvas.before:
            Color(0.2, 0.6, 0.2, 0.2)
            Rectangle(pos=result_header.pos, size=result_header.size)
        result_header.bind(pos=self._update_rect, size=self._update_rect)
        result_header.add_widget(Label(
            text='📜 COMPLETE BIRTH CHART REPORT', bold=True,
            font_size=sp(18), color=(0,0.6,0,1)
        ))
        content.add_widget(result_header)
        
        self.result_scroll = ScrollView(size_hint=(1, None), height=dp(500), bar_width=dp(10))
        self.result_label = Label(
            text='✨ Enter details and click GENERATE',
            size_hint_y=None, font_size=sp(14),
            halign='left', valign='top',
            color=(0.2,0.2,0.2,1),
            padding=(dp(20), dp(20))
        )
        self.result_label.bind(
            width=lambda *x: setattr(self.result_label, 'text_size', (self.result_label.width - dp(40), None)),
            texture_size=lambda *x: setattr(self.result_label, 'height', self.result_label.texture_size[1] + dp(40))
        )
        self.result_scroll.add_widget(self.result_label)
        content.add_widget(self.result_scroll)
        
        # ===== SAVE BUTTON =====
        save_btn = Button(
            text='💾 SAVE REPORT AS TXT',
            size_hint_y=None, height=dp(50),
            background_color=(0.2, 0.4, 0.8, 1),
            color=(1,1,1,1), font_size=sp(18), bold=True,
            disabled=True
        )
        save_btn.bind(on_press=self.save_report)
        self.save_btn = save_btn
        content.add_widget(save_btn)
        
        scroll.add_widget(content)
        main.add_widget(scroll)
        return main
    
    def _update_rect(self, instance, value):
        instance.canvas.before.clear()
        with instance.canvas.before:
            if 'PERSON' in instance.children[0].text:
                Color(0.2, 0.4, 0.8, 0.2)
            elif 'NOTES' in instance.children[0].text:
                Color(0.8, 0.4, 0.2, 0.2)
            else:
                Color(0.2, 0.6, 0.2, 0.2)
            Rectangle(pos=instance.pos, size=instance.size)
    
    def generate_report(self, instance):
        """Generate complete birth chart report"""
        try:
            self.result_label.text = '⏳ Calculating chart... Please wait...'
            
            # Get house system key
            house_map = {'Placidus': 'P', 'Whole Sign': 'W', 'Sripati': 'S', 'Campanus': 'C'}
            house_key = house_map.get(self.house_spinner.text, 'P')
            
            # Calculate chart
            datetime_str = f"{self.date_input.text.strip()} {self.time_input.text.strip()}"
            self.chart_data = self.calculator.calculate_all(
                self.name_input.text.strip() or "Client",
                datetime_str,
                self.place_input.text.strip() or "Mumbai",
                house_key
            )
            
            # Generate report text
            report = self._format_complete_report()
            self.result_label.text = report
            self.save_btn.disabled = False
            
        except Exception as e:
            self.result_label.text = f'❌ ERROR: {str(e)}\n\nCheck date/time format'
            import traceback
            traceback.print_exc()
    
    def _format_complete_report(self):
        """Format ALL 9 sections + User Notes"""
        lines = []
        d = self.chart_data
        bc = d['birth_chart']
        
        # ============================================
        # SECTION 1: BIRTH DETAILS
        # ============================================
        lines.append("=" * 80)
        lines.append("📋 SECTION 1: BIRTH DETAILS")
        lines.append("=" * 80)
        lines.append("")
        
        # FIXED: Use client_info instead of birth_data
        lines.append(f"Name           : {d['client_info']['name']}")
        lines.append(f"Date & Time    : {d['client_info']['birth_datetime']}")
        lines.append(f"Place          : {d['client_info']['place']}")
        lines.append(f"House System   : {d.get('house_system', 'Placidus')}")
        lines.append(f"Ayanamsa       : {bc['ayanamsa']:.4f}° (Lahiri)")
        lines.append(f"Julian Day     : {bc['jd']:.6f}")
        lines.append("")
        
        asc = bc['ascendant']
        asc_sign = asc['sign']
        asc_deg = asc.get('sign_degree_str', f"{asc['position_in_sign']:.2f}°")
        lines.append(f"Ascendant      : {asc_sign} {asc_deg}")
        
        # Ascendant Lord
        asc_lords = {'Aries': 'Mars', 'Taurus': 'Venus', 'Gemini': 'Mercury',
                    'Cancer': 'Moon', 'Leo': 'Sun', 'Virgo': 'Mercury',
                    'Libra': 'Venus', 'Scorpio': 'Mars', 'Sagittarius': 'Jupiter',
                    'Capricorn': 'Saturn', 'Aquarius': 'Saturn', 'Pisces': 'Jupiter'}
        lines.append(f"Ascendant Lord : {asc_lords.get(asc_sign, 'Unknown')}")
        lines.append("")
        
        # ============================================
        # SECTION 2: NAKSHATRA DETAILS (Complete)
        # ============================================
        lines.append("=" * 80)
        lines.append("🌙 SECTION 2: NAKSHATRA DETAILS (Birth Star)")
        lines.append("=" * 80)
        lines.append("")
        
        moon = bc['planets']['Moon']
        nak = moon['nakshatra']
        pada = moon['pada']
        
        lines.append(f"Janma Nakshatra  : {nak}")
        lines.append(f"Nakshatra Lord   : {NAKSHATRA_DATA.get(nak, {}).get('lord', 'Unknown')}")
        lines.append(f"Nakshatra Pada    : {pada}")
        lines.append(f"Nakshatra Deity   : {NAKSHATRA_DATA.get(nak, {}).get('deity', 'Unknown')}")
        lines.append(f"Nakshatra Gana    : {NAKSHATRA_DATA.get(nak, {}).get('gana', 'Unknown')}")
        lines.append(f"Nakshatra Yoni    : {NAKSHATRA_DATA.get(nak, {}).get('yoni', 'Unknown')}")
        lines.append(f"Nakshatra Symbol  : {NAKSHATRA_DATA.get(nak, {}).get('symbol', 'Unknown')}")
        lines.append(f"Nakshatra Element : {NAKSHATRA_DATA.get(nak, {}).get('element', 'Unknown')}")
        lines.append(f"Nakshatra Gender  : {NAKSHATRA_DATA.get(nak, {}).get('gender', 'Unknown')}")
        lines.append(f"Nakshatra Nadi    : {NAKSHATRA_DATA.get(nak, {}).get('nadi', 'Unknown')}")
        lines.append(f"Nakshatra Quality : {NAKSHATRA_DATA.get(nak, {}).get('quality', 'Unknown')}")
        lines.append("")
        
        # ============================================
        # SECTION 3: PLANETARY POSITIONS
        # ============================================
        lines.append("=" * 80)
        lines.append("🪐 SECTION 3: PLANETARY POSITIONS")
        lines.append("=" * 80)
        lines.append("")
        
        lines.append(f"{'Planet':<8} {'Sign':<10} {'Degree':<12} {'Nakshatra':<18} {'Pada':<4} {'House':<5} {'Motion'}")
        lines.append("-" * 75)
        
        for planet in ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']:
            if planet in bc['planets']:
                p = bc['planets'][planet]
                motion = "R" if p.get('retrograde', False) else "D"
                deg = p.get('sign_degree_str', f"{p['degree']:.2f}°")
                lines.append(f"{planet:<8} {p['sign']:<10} {deg:<12} {p['nakshatra']:<18} {p['pada']:<4} {p.get('house', '?'):<5} {motion}")
        lines.append("")
        
        # ============================================
        # SECTION 4: DIVISIONAL CHARTS (D2-D30)
        # ============================================
        lines.append("=" * 80)
        lines.append("📈 SECTION 4: DIVISIONAL CHARTS")
        lines.append("=" * 80)
        lines.append("")
        
        for chart_name in ['D2', 'D3', 'D4', 'D7', 'D9', 'D10', 'D12', 'D16', 'D20', 'D24', 'D27', 'D30']:
            if chart_name in d['divisional_charts']:
                lines.append(f"{chart_name}:")
                chart_data = d['divisional_charts'][chart_name]
                planet_positions = []
                for p in ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn']:
                    if p in chart_data:
                        planet_positions.append(f"{p[:3]}:{chart_data[p]['sign'][:3]}")
                lines.append(f"  {', '.join(planet_positions[:8])}...")
        lines.append("")
        
        # ============================================
        # SECTION 5: PLANETARY STRENGTHS (Shadbala)
        # ============================================
        lines.append("=" * 80)
        lines.append("⚖️ SECTION 5: PLANETARY STRENGTHS (Shadbala)")
        lines.append("=" * 80)
        lines.append("")
        
        lines.append(f"{'Planet':<10} {'Total':<8} {'Percentage':<12} {'Sthana':<8} {'Dig':<6} {'Kala':<6} {'Chesta':<8} {'Naisarg':<8} {'Drik':<6}")
        lines.append("-" * 80)
        
        for planet, strength in d['strengths'].items():
            comp = strength['components']
            lines.append(f"{planet:<10} {strength['total']:<8.1f} {strength['percentage']:<12.1f} "
                        f"{comp['sthāna']:<8} {comp['dig']:<6} {comp['kāla']:<6} "
                        f"{comp['cheṣṭā']:<8} {comp['naisargika']:<8} {comp['dṛk']:<6}")
        lines.append("")
        
        # ============================================
        # SECTION 6: DASHA PERIODS
        # ============================================
        lines.append("=" * 80)
        lines.append("⏳ SECTION 6: VIMSHOTTARI DASHA")
        lines.append("=" * 80)
        lines.append("")
        
        for period in d['dasha_periods'][:3]:
            lines.append(f"{period['mahadasha']} Mahadasha: {period['start']} to {period['end']} ({period['duration_years']} years)")
            for ad in period['antardashas'][:2]:
                lines.append(f"  • {ad['lord']}: {ad['start']} to {ad['end']}")
            lines.append("")
        
        # ============================================
        # SECTION 7: ASHTAKAVARGA
        # ============================================
        lines.append("=" * 80)
        lines.append("🧮 SECTION 7: ASHTAKAVARGA")
        lines.append("=" * 80)
        lines.append("")
        
        total_bindus = sum(d['ashtakavarga']['sarvashtakavarga'].values())
        lines.append(f"Sarvashtakavarga Total: {total_bindus} bindus")
        lines.append("House-wise Points:")
        
        for house in range(1, 13):
            points = d['ashtakavarga']['sarvashtakavarga'].get(house, 0)
            lines.append(f"  House {house:2}: {points} points")
        lines.append("")
        
        # ============================================
        # SECTION 8: RPTABLE HOUSE SCORES
        # ============================================
        lines.append("=" * 80)
        lines.append("📋 SECTION 8: RPTABLE HOUSE SCORES")
        lines.append("=" * 80)
        lines.append("")
        
        lines.append(f"{'House':<6} {'Score':<8} {'Planets':<30} {'Lord':<10} {'Lord Strength':<15}")
        lines.append("-" * 80)
        
        for house in range(1, 13):
            if house in d['rptable']:
                data = d['rptable'][house]
                score = data['score']
                details = data.get('details', {})
                planets = ', '.join(details.get('planets_in_house', []))[:25] or 'None'
                lord = details.get('lord', 'Unknown')
                lord_strength = f"{details.get('lord_strength', 0):.1f}%"
                lines.append(f"House {house:<2}: {score:<7.1f}% {planets:<30} {lord:<10} {lord_strength}")
        lines.append("")
        
        # ============================================
        # SECTION 9: USER NOTES
        # ============================================
        lines.append("=" * 80)
        lines.append("📝 SECTION 9: USER NOTES / COMMENTS")
        lines.append("=" * 80)
        lines.append("")
        
        if self.notes_input.text.strip():
            lines.append(self.notes_input.text.strip())
        else:
            lines.append("[No notes added]")
        lines.append("")
        
        # ============================================
        # FOOTER
        # ============================================
        lines.append("=" * 80)
        lines.append(f"Report generated by NSE Astrology System on {datetime.now().strftime('%d-%m-%Y %H:%M')}")
        lines.append("=" * 80)
        
        return "\n".join(lines)
    
    def save_report(self, instance):
        """Save report to file"""
        if not self.chart_data:
            return
        
        # Android storage path
        if platform == 'android':
            try:
                from android.storage import primary_external_storage_path
                base_path = primary_external_storage_path()
                save_dir = os.path.join(base_path, 'nse_reports')
            except:
                save_dir = 'exports'
        else:
            save_dir = 'exports'
        
        os.makedirs(save_dir, exist_ok=True)
        
        # Generate filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        name = self.name_input.text.strip().replace(' ', '_') or 'Client'
        filename = f"BirthChart_{name}_{timestamp}.txt"
        filepath = os.path.join(save_dir, filename)
        
        # Save file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(self.result_label.text)
        
        # Success popup
        popup = Popup(
            title='✅ REPORT SAVED',
            content=Label(text=f'Saved to:\n{filepath}', halign='center'),
            size_hint=(0.8, 0.4)
        )
        popup.open()

if __name__ == '__main__':
    CompleteBirthChartApp().run()