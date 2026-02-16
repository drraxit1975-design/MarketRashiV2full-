"""
KIVY GUI - Mobile-optimized, APK-ready
Complete interface for NSE Astrology System
WITH USER-DEFINED TIMES FOR TIME SERIES
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelHeader
from kivy.uix.popup import Popup
from kivy.uix.progressbar import ProgressBar
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp, sp
from datetime import datetime, timedelta

# Set mobile-optimized defaults
Window.clearcolor = (0.95, 0.95, 0.95, 1)  # Light gray background

# Import all required modules
from vedic_calculator import RPPyAICalculator
from core.time_series import TimeSeriesGenerator
from core.freezer import RPTableFreezer
from core.rotator import RashiRotator
from core.delta import DeltaCalculator
from export.reporter import TXTReporter
from config import SIGNS, DEFAULT_PLACE, HOUSE_SYSTEMS

class NSEAstrologyApp(App):
    """Main Kivy Application - Mobile Optimized"""
    
    def build(self):
        self.title = "NSE Vedic Astrology"
        
        # ===== INITIALIZE ALL ENGINES - FIXED =====
        print("🚀 Initializing NSE Astrology System...")
        self.calculator = RPPyAICalculator()  # ← CRITICAL FIX
        self.time_series_gen = TimeSeriesGenerator()
        self.freezer = RPTableFreezer()
        self.rotator = RashiRotator()
        self.delta_calc = DeltaCalculator()
        self.reporter = TXTReporter()
        print("✅ All engines initialized")
        
        # Data storage
        self.chart1_data = None
        self.chart2_data = None
        self.ref_delta = None
        self.default_snaps = None
        self.default_deltas = None
        self.frozen_series = None
        self.all_rashi_rotated = None
        self.all_rashi_summaries = None
        
        # Main layout
        main_layout = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))
        
        # Title
        title = Label(
            text='NSE MARKET ASTROLOGY',
            font_size=sp(24),
            bold=True,
            size_hint_y=None,
            height=dp(50),
            color=(0.2, 0.3, 0.8, 1)
        )
        main_layout.add_widget(title)
        
        # ============= INPUT SECTION =============
        input_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(350), spacing=dp(5))
        input_layout.add_widget(Label(text='INPUT PARAMETERS', bold=True, size_hint_y=None, height=dp(30)))
        
        # ----- CHART 1: DATE + TIME (User defined) -----
        date_layout1 = BoxLayout(size_hint_y=None, height=dp(45))
        date_layout1.add_widget(Label(text='Chart 1:', bold=True, size_hint_x=0.2))
        
        self.chart1_date = TextInput(
            text=datetime.now().strftime("%d-%m-%Y"),
            hint_text='DD-MM-YYYY',
            size_hint_x=0.5,
            multiline=False
        )
        date_layout1.add_widget(self.chart1_date)
        
        self.chart1_time = TextInput(
            text='09:15',
            hint_text='HH:MM',
            size_hint_x=0.3,
            multiline=False
        )
        date_layout1.add_widget(self.chart1_time)
        input_layout.add_widget(date_layout1)
        
        # ----- CHART 2: DATE + TIME (User defined) -----
        date_layout2 = BoxLayout(size_hint_y=None, height=dp(45))
        date_layout2.add_widget(Label(text='Chart 2:', bold=True, size_hint_x=0.2))
        
        self.chart2_date = TextInput(
            text=(datetime.now() + timedelta(days=7)).strftime("%d-%m-%Y"),
            hint_text='DD-MM-YYYY',
            size_hint_x=0.5,
            multiline=False
        )
        date_layout2.add_widget(self.chart2_date)
        
        self.chart2_time = TextInput(
            text='15:30',
            hint_text='HH:MM',
            size_hint_x=0.3,
            multiline=False
        )
        date_layout2.add_widget(self.chart2_time)
        input_layout.add_widget(date_layout2)
        
        # ----- PLACE -----
        place_layout = BoxLayout(size_hint_y=None, height=dp(45))
        place_layout.add_widget(Label(text='Place:', bold=True, size_hint_x=0.2))
        self.place = TextInput(
            text=DEFAULT_PLACE,
            size_hint_x=0.8,
            multiline=False
        )
        place_layout.add_widget(self.place)
        input_layout.add_widget(place_layout)
        
        # ----- HOUSE SYSTEM -----
        house_layout = BoxLayout(size_hint_y=None, height=dp(45))
        house_layout.add_widget(Label(text='House:', bold=True, size_hint_x=0.2))
        self.house_system = Spinner(
            text='Placidus (Default)',
            values=list(HOUSE_SYSTEMS.values()),
            size_hint_x=0.8
        )
        house_layout.add_widget(self.house_system)
        input_layout.add_widget(house_layout)
        
        main_layout.add_widget(input_layout)
        
        # ============= CALCULATE BUTTON =============
        self.calc_btn = Button(
            text='CALCULATE REFERENCE CHARTS',
            size_hint_y=None,
            height=dp(50),
            background_color=(0.2, 0.6, 0.2, 1),
            color=(1,1,1,1),
            font_size=sp(16),
            bold=True
        )
        self.calc_btn.bind(on_press=self.calculate_reference)
        main_layout.add_widget(self.calc_btn)
        
        # ============= MODE SELECTION =============
        mode_layout = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))
        mode_layout.add_widget(Label(text='Mode:', bold=True, size_hint_x=0.2))
        
        self.mode_spinner = Spinner(
            text='Default Mode',
            values=['Default Mode', 'Rashi Mode', 'Export All (12 Rashis)'],
            size_hint_x=0.5
        )
        mode_layout.add_widget(self.mode_spinner)
        
        # Rashi Selection (enabled only for Rashi mode)
        self.rashi_spinner = Spinner(
            text='Aries',
            values=SIGNS,
            size_hint_x=0.3,
            disabled=True
        )
        mode_layout.add_widget(self.rashi_spinner)
        
        self.mode_spinner.bind(text=self.on_mode_change)
        main_layout.add_widget(mode_layout)
        
        # ============= REPORT HEADER =============
        header_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(100))
        header_layout.add_widget(Label(
            text='Report Header (Optional - Any Text):',
            size_hint_y=None,
            height=dp(20),
            halign='left'
        ))
        self.header_input = TextInput(
            hint_text='Enter company name, AI prompt, or leave blank...',
            size_hint_y=None,
            height=dp(60),
            multiline=True
        )
        header_layout.add_widget(self.header_input)
        header_layout.add_widget(Label(
            text='(Leave blank for no header)',
            font_size=sp(12),
            color=(0.5,0.5,0.5,1),
            size_hint_y=None,
            height=dp(20)
        ))
        main_layout.add_widget(header_layout)
        
        # ============= GENERATE REPORT BUTTON =============
        self.report_btn = Button(
            text='GENERATE REPORT',
            size_hint_y=None,
            height=dp(50),
            background_color=(0.2, 0.4, 0.8, 1),
            color=(1,1,1,1),
            font_size=sp(16),
            bold=True,
            disabled=True
        )
        self.report_btn.bind(on_press=self.generate_report)
        main_layout.add_widget(self.report_btn)
        
        # ============= STATUS DISPLAY =============
        self.status = Label(
            text='✅ Ready. Enter dates and click CALCULATE.',
            size_hint_y=None,
            height=dp(40),
            color=(0, 0.5, 0, 1),
            font_size=sp(14)
        )
        main_layout.add_widget(self.status)
        
        return main_layout
    
    def on_mode_change(self, spinner, text):
        """Enable/disable rashi selection based on mode"""
        if text == 'Rashi Mode':
            self.rashi_spinner.disabled = False
        else:
            self.rashi_spinner.disabled = True
    
    def calculate_reference(self, instance):
        """Calculate Chart1, Chart2 and generate time series"""
        self.status.text = '⏳ CALCULATING... Please wait 30-60 seconds'
        self.status.color = (0.8, 0.5, 0, 1)
        self.calc_btn.disabled = True
        self.report_btn.disabled = True
        
        # Run calculation in background
        Clock.schedule_once(self._do_calculation, 0.1)
    
    def _do_calculation(self, dt):
        """Perform actual calculations with user-defined times"""
        try:
            # Get house system key
            house_text = self.house_system.text
            house_key = 'P'
            for key, value in HOUSE_SYSTEMS.items():
                if value == house_text:
                    house_key = key
                    break
            
            # ===== GET DATE AND TIME FROM INPUT FIELDS =====
            chart1_date_str = self.chart1_date.text.strip()
            chart1_time_str = self.chart1_time.text.strip()
            chart2_date_str = self.chart2_date.text.strip()
            chart2_time_str = self.chart2_time.text.strip()
            
            # Validate time format
            if ':' not in chart1_time_str:
                chart1_time_str = '09:15'
            if ':' not in chart2_time_str:
                chart2_time_str = '15:30'
            
            # Construct full datetime strings
            chart1_datetime = f"{chart1_date_str} {chart1_time_str}"
            chart2_datetime = f"{chart2_date_str} {chart2_time_str}"
            
            print("\n" + "="*60)
            print("📅 CALCULATION STARTED")
            print("="*60)
            print(f"Chart 1: {chart1_datetime}")
            print(f"Chart 2: {chart2_datetime}")
            print(f"Place: {self.place.text}")
            print(f"House System: {house_key}")
            print(f"Morning time for series: {chart1_time_str}")
            print(f"Evening time for series: {chart2_time_str}")
            print("="*60)
            
            # ===== CALCULATE CHART 1 =====
            self.status.text = '⏳ Calculating Chart 1...'
            self.chart1_data = self.calculator.calculate_all(
                "CHART1", chart1_datetime, self.place.text, house_key
            )
            print(f"✅ Chart 1 complete: {self.chart1_data['birth_chart']['ascendant']['sign']}")
            
            # ===== CALCULATE CHART 2 =====
            self.status.text = '⏳ Calculating Chart 2...'
            self.chart2_data = self.calculator.calculate_all(
                "CHART2", chart2_datetime, self.place.text, house_key
            )
            print(f"✅ Chart 2 complete: {self.chart2_data['birth_chart']['ascendant']['sign']}")
            
            # ===== GENERATE TIME SERIES WITH USER TIMES =====
            self.status.text = '⏳ Generating time series...'
            self.default_snaps = self.time_series_gen.generate_series(
                chart1_date_str,
                chart2_date_str,
                self.place.text,
                house_key,
                morning_time=chart1_time_str,   # ← USER'S MORNING TIME
                evening_time=chart2_time_str     # ← USER'S EVENING TIME
            )
            
            # ===== REPLACE FIRST AND LAST SNAPS WITH EXACT CHARTS =====
            if self.default_snaps and len(self.default_snaps) >= 2:
                # Replace first snap with exact Chart 1
                self.default_snaps[0]['full_data'] = self.chart1_data
                self.default_snaps[0]['ascendant'] = self.chart1_data['birth_chart']['ascendant']
                self.default_snaps[0]['rptable'] = self.chart1_data['rptable']
                self.default_snaps[0]['datetime'] = chart1_datetime
                self.default_snaps[0]['date'] = chart1_date_str
                self.default_snaps[0]['time'] = chart1_time_str
                
                # Replace last snap with exact Chart 2
                self.default_snaps[-1]['full_data'] = self.chart2_data
                self.default_snaps[-1]['ascendant'] = self.chart2_data['birth_chart']['ascendant']
                self.default_snaps[-1]['rptable'] = self.chart2_data['rptable']
                self.default_snaps[-1]['datetime'] = chart2_datetime
                self.default_snaps[-1]['date'] = chart2_date_str
                self.default_snaps[-1]['time'] = chart2_time_str
                
                print(f"✅ First snap: {self.default_snaps[0]['datetime']}")
                print(f"✅ Last snap: {self.default_snaps[-1]['datetime']}")
            
            # ===== CALCULATE REFERENCE DELTA =====
            self.status.text = '⏳ Calculating reference delta...'
            self.ref_delta = self.delta_calc.calculate_chart_comparison(
                self.chart1_data, self.chart2_data
            )
            
            # ===== CALCULATE DEFAULT SEQUENTIAL DELTAS =====
            self.default_deltas = self.delta_calc.calculate_sequential_deltas(
                self.default_snaps
            )
            
            # ===== FREEZE SERIES FOR ROTATION =====
            self.status.text = '⏳ Preparing rotation data...'
            self.frozen_series = self.freezer.freeze_series(self.default_snaps)
            
            # ===== PRE-CALCULATE ALL RASHI ROTATIONS =====
            self.status.text = '⏳ Pre-calculating 12 Rashi perspectives...'
            self.all_rashi_rotated = self.rotator.rotate_all_rashis(self.frozen_series)
            
            # ===== CALCULATE SUMMARIES FOR ALL RASHIS =====
            self.all_rashi_summaries = {}
            for rashi in SIGNS:
                series = self.all_rashi_rotated[rashi]
                self.all_rashi_summaries[rashi] = self.delta_calc.calculate_first_last_delta(series)
            
            # ===== SUCCESS =====
            print("="*60)
            print("✅ ALL CALCULATIONS COMPLETE!")
            print(f"   Morning time used: {chart1_time_str}")
            print(f"   Evening time used: {chart2_time_str}")
            print("="*60)
            
            self.status.text = f'✅ READY! {len(self.default_snaps)} snaps calculated. Times: {chart1_time_str} / {chart2_time_str}'
            self.status.color = (0, 0.5, 0, 1)
            self.report_btn.disabled = False
            
        except Exception as e:
            print(f"\n❌ ERROR: {e}")
            import traceback
            traceback.print_exc()
            
            self.status.text = f'❌ ERROR: {str(e)[:50]}... Check dates and time format'
            self.status.color = (0.8, 0, 0, 1)
        
        self.calc_btn.disabled = False
    
    def generate_report(self, instance):
        """Generate report based on selected mode"""
        try:
            mode_text = self.mode_spinner.text
            user_header = self.header_input.text
            
            self.status.text = '⏳ Generating report...'
            self.status.color = (0.8, 0.5, 0, 1)
            self.report_btn.disabled = True
            
            # Determine mode
            if mode_text == 'Default Mode':
                report_content, filename = self.reporter.generate_report(
                    chart1_data=self.chart1_data,
                    chart2_data=self.chart2_data,
                    chart2_vs_ch1_delta=self.ref_delta,
                    default_snaps=self.default_snaps,
                    default_deltas=self.default_deltas,
                    mode="default",
                    user_header=user_header
                )
                mode_name = "Default"
                
            elif mode_text == 'Rashi Mode':
                selected_rashi = self.rashi_spinner.text
                rotated_series = self.rotator.rotate_entire_series(
                    self.frozen_series, selected_rashi
                )
                
                report_content, filename = self.reporter.generate_report(
                    chart1_data=self.chart1_data,
                    chart2_data=self.chart2_data,
                    chart2_vs_ch1_delta=self.ref_delta,
                    selected_rashi_series=rotated_series,
                    mode="rashi",
                    selected_rashi=selected_rashi,
                    user_header=user_header
                )
                mode_name = f"{selected_rashi}"
                
            else:  # Export All
                report_content, filename = self.reporter.generate_report(
                    chart1_data=self.chart1_data,
                    chart2_data=self.chart2_data,
                    chart2_vs_ch1_delta=self.ref_delta,
                    all_rashi_rotated=self.all_rashi_rotated,
                    all_rashi_summaries=self.all_rashi_summaries,
                    mode="export_all",
                    user_header=user_header
                )
                mode_name = "All 12 Rashis"
            
            # Show success popup
            popup = Popup(
                title='✅ REPORT GENERATED',
                content=Label(
                    text=f'Mode: {mode_name}\n\nFile saved to:\n{filename}\n\nCheck nse_reports folder',
                    halign='center'
                ),
                size_hint=(0.8, 0.5)
            )
            popup.open()
            
            self.status.text = f'✅ Report saved: {os.path.basename(filename)}'
            self.status.color = (0, 0.5, 0, 1)
            
        except Exception as e:
            print(f"\n❌ REPORT ERROR: {e}")
            import traceback
            traceback.print_exc()
            
            self.status.text = f'❌ Report error: {str(e)[:50]}...'
            self.status.color = (0.8, 0, 0, 1)
        
        self.report_btn.disabled = False