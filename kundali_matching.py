"""
KUNDALI MATCHING SYSTEM - Astakoota Guna Milan
100% STANDALONE - NO CHANGES to existing code
APK Ready - Just add this ONE file and rebuild APK
Uses your vedic_calculator.py for calculations
"""

import os
import sys
import math
from datetime import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.utils import platform

# Import your existing calculator - NO CHANGES NEEDED
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from vedic_calculator import RPPyAICalculator

class KundaliMatchingApp(App):
    """
    COMPLETE KUNDALI MATCHING SYSTEM
    - Astakoota Guna Milan (36 points)
    - Mangal Dosha Check
    - Nadi, Bhakoot, Gana, etc.
    - Save reports to nse_reports folder
    - APK Ready - No changes to existing code
    """
    
    def build(self):
        Window.clearcolor = (0.95, 0.95, 0.95, 1)
        
        # Initialize calculator
        self.calculator = RPPyAICalculator()
        
        # Store chart data
        self.boy_chart = None
        self.girl_chart = None
        self.matching_result = None
        
        # Main layout
        main = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # ===== TITLE =====
        title = Label(
            text='💍 KUNDALI MATCHING - ASTAKOOTA MILAN',
            size_hint_y=None,
            height=dp(60),
            font_size=sp(22),
            bold=True,
            color=(0.8, 0.2, 0.2, 1),
            outline_width=2
        )
        main.add_widget(title)
        
        # ===== SCROLLABLE INPUT SECTION =====
        scroll = ScrollView(size_hint=(1, 0.9), bar_width=dp(10))
        content = BoxLayout(orientation='vertical', spacing=dp(15), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # ----- BOY / GROOM SECTION -----
        boy_header = BoxLayout(size_hint_y=None, height=dp(40))
        with boy_header.canvas.before:
            Color(0.2, 0.4, 0.8, 0.2)
            Rectangle(pos=boy_header.pos, size=boy_header.size)
        boy_header.bind(pos=self._update_rect, size=self._update_rect)
        
        boy_label = Label(
            text='👨 BOY / GROOM DETAILS',
            size_hint_y=None,
            height=dp(40),
            font_size=sp(18),
            bold=True,
            color=(0, 0, 0.8, 1),
            halign='left'
        )
        boy_header.add_widget(boy_label)
        content.add_widget(boy_header)
        
        # Boy input grid
        boy_grid = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(150))
        boy_grid.padding = dp(10)
        
        boy_grid.add_widget(Label(text='Date (DD-MM-YYYY):', halign='right', size_hint_x=0.4))
        self.boy_date = TextInput(
            text=datetime.now().strftime("%d-%m-%Y"),
            multiline=False,
            hint_text='DD-MM-YYYY',
            size_hint_x=0.6
        )
        boy_grid.add_widget(self.boy_date)
        
        boy_grid.add_widget(Label(text='Time (HH:MM):', halign='right', size_hint_x=0.4))
        self.boy_time = TextInput(
            text='09:15',
            multiline=False,
            hint_text='HH:MM',
            size_hint_x=0.6
        )
        boy_grid.add_widget(self.boy_time)
        
        boy_grid.add_widget(Label(text='Place:', halign='right', size_hint_x=0.4))
        self.boy_place = TextInput(
            text='Mumbai',
            multiline=False,
            size_hint_x=0.6
        )
        boy_grid.add_widget(self.boy_place)
        
        boy_grid.add_widget(Label(text='Name (Optional):', halign='right', size_hint_x=0.4))
        self.boy_name = TextInput(
            text='Boy',
            multiline=False,
            size_hint_x=0.6
        )
        boy_grid.add_widget(self.boy_name)
        
        content.add_widget(boy_grid)
        
        # ----- GIRL / BRIDE SECTION -----
        girl_header = BoxLayout(size_hint_y=None, height=dp(40))
        with girl_header.canvas.before:
            Color(0.8, 0.2, 0.4, 0.2)
            Rectangle(pos=girl_header.pos, size=girl_header.size)
        girl_header.bind(pos=self._update_rect, size=self._update_rect)
        
        girl_label = Label(
            text='👩 GIRL / BRIDE DETAILS',
            size_hint_y=None,
            height=dp(40),
            font_size=sp(18),
            bold=True,
            color=(0.8, 0, 0.4, 1),
            halign='left'
        )
        girl_header.add_widget(girl_label)
        content.add_widget(girl_header)
        
        # Girl input grid
        girl_grid = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(150))
        girl_grid.padding = dp(10)
        
        girl_grid.add_widget(Label(text='Date (DD-MM-YYYY):', halign='right', size_hint_x=0.4))
        self.girl_date = TextInput(
            text=datetime.now().strftime("%d-%m-%Y"),
            multiline=False,
            hint_text='DD-MM-YYYY',
            size_hint_x=0.6
        )
        girl_grid.add_widget(self.girl_date)
        
        girl_grid.add_widget(Label(text='Time (HH:MM):', halign='right', size_hint_x=0.4))
        self.girl_time = TextInput(
            text='15:30',
            multiline=False,
            hint_text='HH:MM',
            size_hint_x=0.6
        )
        girl_grid.add_widget(self.girl_time)
        
        girl_grid.add_widget(Label(text='Place:', halign='right', size_hint_x=0.4))
        self.girl_place = TextInput(
            text='Mumbai',
            multiline=False,
            size_hint_x=0.6
        )
        girl_grid.add_widget(self.girl_place)
        
        girl_grid.add_widget(Label(text='Name (Optional):', halign='right', size_hint_x=0.4))
        self.girl_name = TextInput(
            text='Girl',
            multiline=False,
            size_hint_x=0.6
        )
        girl_grid.add_widget(self.girl_name)
        
        content.add_widget(girl_grid)
        
        # ----- CALCULATE BUTTON -----
        calc_btn = Button(
            text='🔮 CALCULATE KUNDALI MATCHING',
            size_hint_y=None,
            height=dp(60),
            background_color=(0.8, 0.2, 0.2, 1),
            color=(1,1,1,1),
            font_size=sp(20),
            bold=True
        )
        calc_btn.bind(on_press=self.calculate_matching)
        content.add_widget(calc_btn)
        
        # ----- RESULT DISPLAY AREA -----
        self.result_scroll = ScrollView(
            size_hint=(1, None),
            height=dp(400),
            bar_width=dp(10)
        )
        
        self.result_label = Label(
            text='✨ Enter details and click CALCULATE',
            size_hint_y=None,
            font_size=sp(16),
            halign='left',
            valign='top',
            color=(0.2, 0.2, 0.2, 1),
            padding=(dp(20), dp(20))
        )
        self.result_label.bind(
            width=lambda *x: setattr(self.result_label, 'text_size', 
                                    (self.result_label.width - dp(40), None)),
            texture_size=lambda *x: setattr(self.result_label, 'height', 
                                          self.result_label.texture_size[1] + dp(40))
        )
        
        self.result_scroll.add_widget(self.result_label)
        content.add_widget(self.result_scroll)
        
        # ----- SAVE REPORT BUTTON -----
        save_btn = Button(
            text='💾 SAVE MATCHING REPORT',
            size_hint_y=None,
            height=dp(50),
            background_color=(0.2, 0.6, 0.2, 1),
            color=(1,1,1,1),
            font_size=sp(18),
            bold=True,
            disabled=True
        )
        save_btn.bind(on_press=self.save_report)
        self.save_btn = save_btn
        content.add_widget(save_btn)
        
        scroll.add_widget(content)
        main.add_widget(scroll)
        
        return main
    
    def _update_rect(self, instance, value):
        """Update rectangle position for header backgrounds"""
        instance.canvas.before.clear()
        with instance.canvas.before:
            Color(0.2, 0.4, 0.8, 0.1) if 'Boy' in instance.children[0].text else Color(0.8, 0.2, 0.4, 0.1)
            Rectangle(pos=instance.pos, size=instance.size)
    
    def calculate_matching(self, instance):
        """Calculate complete Kundali matching"""
        try:
            self.result_label.text = '⏳ Calculating charts... Please wait...'
            
            # Get boy chart
            boy_datetime = f"{self.boy_date.text.strip()} {self.boy_time.text.strip()}"
            self.boy_chart = self.calculator.calculate_all(
                self.boy_name.text.strip() or "Boy",
                boy_datetime,
                self.boy_place.text.strip() or "Mumbai",
                'P'
            )
            
            # Get girl chart
            girl_datetime = f"{self.girl_date.text.strip()} {self.girl_time.text.strip()}"
            self.girl_chart = self.calculator.calculate_all(
                self.girl_name.text.strip() or "Girl",
                girl_datetime,
                self.girl_place.text.strip() or "Mumbai",
                'P'
            )
            
            # Calculate matching
            self.matching_result = self._calculate_ashtakoota()
            
            # Display results
            self._display_results()
            
            # Enable save button
            self.save_btn.disabled = False
            
        except Exception as e:
            self.result_label.text = f'❌ ERROR: {str(e)}\n\nCheck dates and time format'
            print(f"Error: {e}")
            import traceback
            traceback.print_exc()
    
    def _calculate_ashtakoota(self):
        """Calculate 36-point Astakoota matching"""
        result = {
            'boy': {
                'name': self.boy_name.text.strip() or "Boy",
                'moon_sign': '',
                'moon_nakshatra': '',
                'gana': '',
                'nadi': '',
                'gotra': '',
                'mangal': False
            },
            'girl': {
                'name': self.girl_name.text.strip() or "Girl",
                'moon_sign': '',
                'moon_nakshatra': '',
                'gana': '',
                'nadi': '',
                'gotra': '',
                'mangal': False
            },
            'guna': {},
            'total_points': 0,
            'max_points': 36,
            'verdict': '',
            'mangal_dosha': False,
            'recommendations': []
        }
        
        # Get Moon data for both
        boy_moon = self.boy_chart['birth_chart']['planets']['Moon']
        girl_moon = self.girl_chart['birth_chart']['planets']['Moon']
        
        boy_moon_sign = boy_moon['sign']
        girl_moon_sign = girl_moon['sign']
        
        boy_nak = boy_moon['nakshatra']
        girl_nak = girl_moon['nakshatra']
        
        result['boy']['moon_sign'] = boy_moon_sign
        result['boy']['moon_nakshatra'] = boy_nak
        result['girl']['moon_sign'] = girl_moon_sign
        result['girl']['moon_nakshatra'] = girl_nak
        
        # ===== 1. VARNA (1 point) =====
        varna_points = self._calculate_varna(boy_moon_sign, girl_moon_sign)
        result['guna']['Varna'] = {'points': varna_points, 'max': 1, 'description': 'Spiritual compatibility'}
        result['total_points'] += varna_points
        
        # ===== 2. VASHYA (2 points) =====
        vashya_points = self._calculate_vashya(boy_moon_sign, girl_moon_sign)
        result['guna']['Vashya'] = {'points': vashya_points, 'max': 2, 'description': 'Mutual attraction'}
        result['total_points'] += vashya_points
        
        # ===== 3. TARA (3 points) =====
        tara_points = self._calculate_tara(boy_nak, girl_nak)
        result['guna']['Tara'] = {'points': tara_points, 'max': 3, 'description': 'Birth star compatibility'}
        result['total_points'] += tara_points
        
        # ===== 4. YONI (4 points) =====
        yoni_points = self._calculate_yoni(boy_nak, girl_nak)
        result['guna']['Yoni'] = {'points': yoni_points, 'max': 4, 'description': 'Sexual compatibility'}
        result['total_points'] += yoni_points
        
        # ===== 5. GRAHA MAITRI (5 points) =====
        maitri_points = self._calculate_maitri(boy_moon_sign, girl_moon_sign)
        result['guna']['Graha Maitri'] = {'points': maitri_points, 'max': 5, 'description': 'Mental compatibility'}
        result['total_points'] += maitri_points
        
        # ===== 6. GANA (6 points) =====
        gana_points, boy_gana, girl_gana = self._calculate_gana(boy_nak, girl_nak)
        result['guna']['Gana'] = {'points': gana_points, 'max': 6, 'description': 'Temperament compatibility'}
        result['boy']['gana'] = boy_gana
        result['girl']['gana'] = girl_gana
        result['total_points'] += gana_points
        
        # ===== 7. BHAKOOTA (7 points) =====
        bhakoota_points = self._calculate_bhakoota(boy_moon_sign, girl_moon_sign)
        result['guna']['Bhakoota'] = {'points': bhakoota_points, 'max': 7, 'description': 'Family compatibility'}
        result['total_points'] += bhakoota_points
        
        # ===== 8. NADI (8 points) =====
        nadi_points, boy_nadi, girl_nadi = self._calculate_nadi(boy_nak, girl_nak)
        result['guna']['Nadi'] = {'points': nadi_points, 'max': 8, 'description': 'Health & progeny'}
        result['boy']['nadi'] = boy_nadi
        result['girl']['nadi'] = girl_nadi
        result['total_points'] += nadi_points
        
        # ===== MANGAL DOSHA CHECK =====
        boy_mangal = self._check_mangal_dosha(self.boy_chart)
        girl_mangal = self._check_mangal_dosha(self.girl_chart)
        result['boy']['mangal'] = boy_mangal
        result['girl']['mangal'] = girl_mangal
        result['mangal_dosha'] = boy_mangal or girl_mangal
        
        # ===== VERDICT =====
        percentage = (result['total_points'] / result['max_points']) * 100
        
        if percentage >= 70:
            result['verdict'] = '✨ EXCELLENT MATCH - Highly Compatible'
            result['recommendations'].append('Very good compatibility for marriage')
        elif percentage >= 60:
            result['verdict'] = '✅ GOOD MATCH - Compatible'
            result['recommendations'].append('Good compatibility with minor adjustments')
        elif percentage >= 50:
            result['verdict'] = '⚠️ AVERAGE MATCH - Acceptable'
            result['recommendations'].append('Average compatibility, remedies recommended')
        elif percentage >= 36:
            result['verdict'] = '⚠️ BELOW AVERAGE - Needs Remedies'
            result['recommendations'].append('Perform remedies to strengthen compatibility')
        else:
            result['verdict'] = '❌ POOR MATCH - Not Recommended'
            result['recommendations'].append('Serious incompatibility, reconsider match')
        
        # Mangal dosha recommendation
        if result['mangal_dosha']:
            if boy_mangal and girl_mangal:
                result['recommendations'].append('Both have Mangal Dosha - Cancels out, acceptable')
            else:
                result['recommendations'].append('Mangal Dosha present - Perform Kumbh Vivah remedy')
        
        return result
    
    def _calculate_varna(self, boy_sign, girl_sign):
        """Varna: 1 point"""
        varna_map = {
            'Aries': 1, 'Leo': 1, 'Sagittarius': 1,  # Kshatriya
            'Taurus': 2, 'Virgo': 2, 'Capricorn': 2,  # Vaishya
            'Gemini': 3, 'Libra': 3, 'Aquarius': 3,  # Shudra
            'Cancer': 4, 'Scorpio': 4, 'Pisces': 4   # Brahmin
        }
        return 1 if varna_map.get(boy_sign, 0) == varna_map.get(girl_sign, 0) else 0
    
    def _calculate_vashya(self, boy_sign, girl_sign):
        """Vashya: 2 points"""
        vashya_map = {
            'Aries': 'Chatushpad', 'Taurus': 'Chatushpad', 'Leo': 'Chatushpad', 'Sagittarius': 'Chatushpad',
            'Gemini': 'Manav', 'Virgo': 'Manav', 'Libra': 'Manav', 'Aquarius': 'Manav',
            'Cancer': 'Jalachar', 'Scorpio': 'Jalachar', 'Pisces': 'Jalachar',
            'Capricorn': 'Vanchar', 'Libra': 'Keet', 'Scorpio': 'Keet'
        }
        return 2 if vashya_map.get(boy_sign, '') == vashya_map.get(girl_sign, '') else 0
    
    def _calculate_tara(self, boy_nak, girl_nak):
        """Tara: 3 points"""
        nak_list = ['Ashwini', 'Bharani', 'Krittika', 'Rohini', 'Mrigashira',
                   'Ardra', 'Punarvasu', 'Pushya', 'Ashlesha', 'Magha',
                   'Purva Phalguni', 'Uttara Phalguni', 'Hasta', 'Chitra',
                   'Swati', 'Vishakha', 'Anuradha', 'Jyeshtha', 'Mula',
                   'Purva Ashadha', 'Uttara Ashadha', 'Shravana', 'Dhanishta',
                   'Shatabhisha', 'Purva Bhadrapada', 'Uttara Bhadrapada', 'Revati']
        
        try:
            boy_idx = nak_list.index(boy_nak) + 1
            girl_idx = nak_list.index(girl_nak) + 1
            diff = abs(boy_idx - girl_idx) % 27
            
            if diff in [0, 3, 5, 7, 9, 12, 15, 18, 21, 24, 26]:
                return 3
            elif diff in [1, 4, 6, 8, 10, 13, 16, 19, 22, 25]:
                return 2
            else:
                return 1
        except:
            return 1
    
    def _calculate_yoni(self, boy_nak, girl_nak):
        """Yoni: 4 points"""
        yoni_map = {
            'Ashwini': 'Horse', 'Bharani': 'Elephant', 'Krittika': 'Sheep',
            'Rohini': 'Serpent', 'Mrigashira': 'Serpent', 'Ardra': 'Dog',
            'Punarvasu': 'Cat', 'Pushya': 'Sheep', 'Ashlesha': 'Cat',
            'Magha': 'Rat', 'Purva Phalguni': 'Rat', 'Uttara Phalguni': 'Cow',
            'Hasta': 'Buffalo', 'Chitra': 'Tiger', 'Swati': 'Buffalo',
            'Vishakha': 'Tiger', 'Anuradha': 'Hare', 'Jyeshtha': 'Hare',
            'Mula': 'Dog', 'Purva Ashadha': 'Monkey', 'Uttara Ashadha': 'Mongoose',
            'Shravana': 'Monkey', 'Dhanishta': 'Lion', 'Shatabhisha': 'Horse',
            'Purva Bhadrapada': 'Lion', 'Uttara Bhadrapada': 'Cow', 'Revati': 'Elephant'
        }
        return 4 if yoni_map.get(boy_nak, '') == yoni_map.get(girl_nak, '') else 0
    
    def _calculate_maitri(self, boy_sign, girl_sign):
        """Graha Maitri: 5 points"""
        lord_map = {
            'Aries': 'Mars', 'Scorpio': 'Mars',
            'Taurus': 'Venus', 'Libra': 'Venus',
            'Gemini': 'Mercury', 'Virgo': 'Mercury',
            'Cancer': 'Moon',
            'Leo': 'Sun',
            'Sagittarius': 'Jupiter', 'Pisces': 'Jupiter',
            'Capricorn': 'Saturn', 'Aquarius': 'Saturn'
        }
        
        # Friendship rules
        friends = {
            'Sun': ['Moon', 'Mars', 'Jupiter'],
            'Moon': ['Sun', 'Mercury'],
            'Mars': ['Sun', 'Moon', 'Jupiter'],
            'Mercury': ['Sun', 'Venus'],
            'Jupiter': ['Sun', 'Moon', 'Mars'],
            'Venus': ['Mercury', 'Saturn'],
            'Saturn': ['Mercury', 'Venus']
        }
        
        boy_lord = lord_map.get(boy_sign, '')
        girl_lord = lord_map.get(girl_sign, '')
        
        if boy_lord == girl_lord:
            return 5
        elif girl_lord in friends.get(boy_lord, []):
            return 5
        elif boy_lord in friends.get(girl_lord, []):
            return 3
        else:
            return 1
    
    def _calculate_gana(self, boy_nak, girl_nak):
        """Gana: 6 points"""
        gana_map = {
            'Ashwini': 'Deva', 'Bharani': 'Manushya', 'Krittika': 'Rakshasa',
            'Rohini': 'Manushya', 'Mrigashira': 'Deva', 'Ardra': 'Manushya',
            'Punarvasu': 'Deva', 'Pushya': 'Deva', 'Ashlesha': 'Rakshasa',
            'Magha': 'Rakshasa', 'Purva Phalguni': 'Manushya', 'Uttara Phalguni': 'Manushya',
            'Hasta': 'Deva', 'Chitra': 'Rakshasa', 'Swati': 'Deva',
            'Vishakha': 'Rakshasa', 'Anuradha': 'Deva', 'Jyeshtha': 'Rakshasa',
            'Mula': 'Rakshasa', 'Purva Ashadha': 'Manushya', 'Uttara Ashadha': 'Manushya',
            'Shravana': 'Deva', 'Dhanishta': 'Rakshasa', 'Shatabhisha': 'Rakshasa',
            'Purva Bhadrapada': 'Manushya', 'Uttara Bhadrapada': 'Manushya', 'Revati': 'Deva'
        }
        
        boy_gana = gana_map.get(boy_nak, 'Manushya')
        girl_gana = gana_map.get(girl_nak, 'Manushya')
        
        if boy_gana == girl_gana:
            return 6, boy_gana, girl_gana
        elif (boy_gana == 'Deva' and girl_gana == 'Manushya') or \
             (boy_gana == 'Manushya' and girl_gana == 'Deva'):
            return 5, boy_gana, girl_gana
        else:
            return 1, boy_gana, girl_gana
    
    def _calculate_bhakoota(self, boy_sign, girl_sign):
        """Bhakoota: 7 points"""
        signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo',
                 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
        
        try:
            boy_pos = signs.index(boy_sign) + 1
            girl_pos = signs.index(girl_sign) + 1
            diff = abs(boy_pos - girl_pos)
            
            if diff in [2, 4, 6, 8, 9, 11]:
                return 0
            else:
                return 7
        except:
            return 0
    
    def _calculate_nadi(self, boy_nak, girl_nak):
        """Nadi: 8 points"""
        nadi_map = {
            'Ashwini': 'Aadi', 'Bharani': 'Madhya', 'Krittika': 'Antya',
            'Rohini': 'Aadi', 'Mrigashira': 'Madhya', 'Ardra': 'Antya',
            'Punarvasu': 'Aadi', 'Pushya': 'Madhya', 'Ashlesha': 'Antya',
            'Magha': 'Aadi', 'Purva Phalguni': 'Madhya', 'Uttara Phalguni': 'Antya',
            'Hasta': 'Aadi', 'Chitra': 'Madhya', 'Swati': 'Antya',
            'Vishakha': 'Aadi', 'Anuradha': 'Madhya', 'Jyeshtha': 'Antya',
            'Mula': 'Aadi', 'Purva Ashadha': 'Madhya', 'Uttara Ashadha': 'Antya',
            'Shravana': 'Aadi', 'Dhanishta': 'Madhya', 'Shatabhisha': 'Antya',
            'Purva Bhadrapada': 'Aadi', 'Uttara Bhadrapada': 'Madhya', 'Revati': 'Antya'
        }
        
        boy_nadi = nadi_map.get(boy_nak, 'Aadi')
        girl_nadi = nadi_map.get(girl_nak, 'Aadi')
        
        if boy_nadi != girl_nadi:
            return 8, boy_nadi, girl_nadi
        else:
            return 0, boy_nadi, girl_nadi
    
    def _check_mangal_dosha(self, chart):
        """Check Mangal Dosha - Mars in 1,4,7,8,12 houses"""
        try:
            mars_data = chart['birth_chart']['planets']['Mars']
            mars_house = mars_data.get('house', 0)
            return mars_house in [1, 4, 7, 8, 12]
        except:
            return False
    
    def _display_results(self):
        """Display matching results beautifully"""
        r = self.matching_result
        
        lines = []
        lines.append("=" * 80)
        lines.append(f"💍 KUNDALI MATCHING REPORT")
        lines.append("=" * 80)
        lines.append("")
        
        # Boy/Girl Details
        lines.append(f"👨 {r['boy']['name']}:")
        lines.append(f"   Moon Sign: {r['boy']['moon_sign']}")
        lines.append(f"   Nakshatra: {r['boy']['moon_nakshatra']}")
        lines.append(f"   Gana: {r['boy']['gana']}")
        lines.append(f"   Nadi: {r['boy']['nadi']}")
        lines.append(f"   Mangal Dosha: {'✅ Yes' if r['boy']['mangal'] else '❌ No'}")
        lines.append("")
        
        lines.append(f"👩 {r['girl']['name']}:")
        lines.append(f"   Moon Sign: {r['girl']['moon_sign']}")
        lines.append(f"   Nakshatra: {r['girl']['moon_nakshatra']}")
        lines.append(f"   Gana: {r['girl']['gana']}")
        lines.append(f"   Nadi: {r['girl']['nadi']}")
        lines.append(f"   Mangal Dosha: {'✅ Yes' if r['girl']['mangal'] else '❌ No'}")
        lines.append("")
        
        # Guna Milan Table
        lines.append("📊 ASTAKOOTA GUNA MILAN")
        lines.append("-" * 80)
        lines.append(f"{'Guna':<15} {'Points':<10} {'Max':<10} {'Description':<30}")
        lines.append("-" * 80)
        
        for guna, data in r['guna'].items():
            lines.append(f"{guna:<15} {data['points']}/{data['max']:<9} {data['max']:<10} {data['description']:<30}")
        
        lines.append("-" * 80)
        lines.append(f"{'TOTAL':<15} {r['total_points']}/{r['max_points']:<9} {r['max_points']:<10}")
        lines.append("")
        
        # Percentage
        percentage = (r['total_points'] / r['max_points']) * 100
        lines.append(f"📈 Compatibility: {percentage:.1f}%")
        lines.append("")
        
        # Verdict
        lines.append(f"⚖️ VERDICT: {r['verdict']}")
        lines.append("")
        
        # Mangal Dosha
        if r['mangal_dosha']:
            lines.append("🔥 MANGAL DOSHA: PRESENT")
        else:
            lines.append("✅ MANGAL DOSHA: NOT PRESENT")
        lines.append("")
        
        # Recommendations
        lines.append("💝 RECOMMENDATIONS:")
        for rec in r['recommendations']:
            lines.append(f"  • {rec}")
        
        lines.append("")
        lines.append("=" * 80)
        lines.append("Report generated by NSE Astrology System")
        lines.append("=" * 80)
        
        self.result_label.text = "\n".join(lines)
    
    def save_report(self, instance):
        """Save matching report to file"""
        if not self.matching_result:
            return
        
        # Get save path based on platform
        if platform == 'android':
            try:
                from android.storage import primary_external_storage_path
                base_path = primary_external_storage_path()
                save_dir = os.path.join(base_path, 'nse_reports')
            except:
                save_dir = 'exports'
        else:
            save_dir = 'exports'
        
        # Create directory
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)
        
        # Generate filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        boy_name = self.boy_name.text.strip() or "Boy"
        girl_name = self.girl_name.text.strip() or "Girl"
        filename = f"Kundali_Matching_{boy_name}_{girl_name}_{timestamp}.txt"
        filepath = os.path.join(save_dir, filename)
        
        # Save file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(self.result_label.text)
        
        # Show success popup
        popup = Popup(
            title='✅ REPORT SAVED',
            content=Label(
                text=f'File saved to:\n{filepath}',
                halign='center'
            ),
            size_hint=(0.8, 0.4)
        )
        popup.open()


if __name__ == '__main__':
    KundaliMatchingApp().run()