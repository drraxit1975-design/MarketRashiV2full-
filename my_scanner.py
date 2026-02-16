"""
NSE MARKET SCANNER - Time Series Analysis with Full GUI Report
APK Ready - Standalone module, NO CHANGES to existing code
Shows: Chart1, Chart2, Reference Delta, 14 Snaps, Delta Sequence, User Notes
"""

import os
import sys
from datetime import datetime, timedelta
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
from core.time_series import TimeSeriesGenerator
from core.delta import DeltaCalculator

class MarketScannerApp(App):
    """NSE Market Scanner - Complete Time Series Analysis with GUI Report"""
    
    def build(self):
        Window.clearcolor = (0.95, 0.95, 0.95, 1)
        
        # Initialize engines
        self.calculator = RPPyAICalculator()
        self.time_series = TimeSeriesGenerator()
        self.delta_calc = DeltaCalculator()
        
        # Store data
        self.chart1_data = None
        self.chart2_data = None
        self.ref_delta = None
        self.snaps = None
        self.deltas = None
        
        # Main layout
        main = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(15))
        
        # Title
        title = Label(
            text='📈 NSE MARKET SCANNER',
            size_hint_y=None, height=dp(60),
            font_size=sp(24), bold=True,
            color=(0.2, 0.4, 0.8, 1)
        )
        main.add_widget(title)
        
        # Scrollable content
        scroll = ScrollView(size_hint=(1, 0.9), bar_width=dp(10))
        content = BoxLayout(orientation='vertical', spacing=dp(15), size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # ===== PERIOD SETUP HEADER =====
        period_header = BoxLayout(size_hint_y=None, height=dp(40))
        with period_header.canvas.before:
            Color(0.2, 0.4, 0.8, 0.2)
            Rectangle(pos=period_header.pos, size=period_header.size)
        period_header.bind(pos=self._update_rect, size=self._update_rect)
        period_header.add_widget(Label(
            text='📅 PERIOD SETUP', bold=True,
            font_size=sp(18), color=(0,0,0.8,1)
        ))
        content.add_widget(period_header)
        
        # ===== INPUT GRID =====
        input_grid = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(200), padding=dp(10))
        
        # Chart 1 Date
        input_grid.add_widget(Label(text='Chart 1 Date:', halign='right', size_hint_x=0.3))
        self.chart1_date = TextInput(
            text=datetime.now().strftime("%d-%m-%Y"),
            multiline=False, size_hint_x=0.7
        )
        input_grid.add_widget(self.chart1_date)
        
        # Chart 1 Time (Fixed 09:15)
        input_grid.add_widget(Label(text='Chart 1 Time:', halign='right', size_hint_x=0.3))
        self.chart1_time = TextInput(
            text='09:15', multiline=False, size_hint_x=0.7,
            readonly=True, background_color=(0.9,0.9,0.9,1)
        )
        input_grid.add_widget(self.chart1_time)
        
        # Chart 2 Date
        input_grid.add_widget(Label(text='Chart 2 Date:', halign='right', size_hint_x=0.3))
        self.chart2_date = TextInput(
            text=(datetime.now() + timedelta(days=7)).strftime("%d-%m-%Y"),
            multiline=False, size_hint_x=0.7
        )
        input_grid.add_widget(self.chart2_date)
        
        # Chart 2 Time (Fixed 15:30)
        input_grid.add_widget(Label(text='Chart 2 Time:', halign='right', size_hint_x=0.3))
        self.chart2_time = TextInput(
            text='15:30', multiline=False, size_hint_x=0.7,
            readonly=True, background_color=(0.9,0.9,0.9,1)
        )
        input_grid.add_widget(self.chart2_time)
        
        # Place
        input_grid.add_widget(Label(text='Place:', halign='right', size_hint_x=0.3))
        self.place_input = TextInput(
            text='Mumbai', multiline=False, size_hint_x=0.7
        )
        input_grid.add_widget(self.place_input)
        
        # House System
        input_grid.add_widget(Label(text='House System:', halign='right', size_hint_x=0.3))
        self.house_spinner = Spinner(
            text='Placidus',
            values=['Placidus', 'Whole Sign', 'Sripati', 'Campanus'],
            size_hint_x=0.7
        )
        input_grid.add_widget(self.house_spinner)
        
        # Session Name
        input_grid.add_widget(Label(text='Session Name:', halign='right', size_hint_x=0.3))
        self.session_name = TextInput(
            text=f"Week {datetime.now().strftime('%U')}",
            multiline=False, size_hint_x=0.7
        )
        input_grid.add_widget(self.session_name)
        
        content.add_widget(input_grid)
        
        # ===== USER NOTES SECTION =====
        notes_header = BoxLayout(size_hint_y=None, height=dp(40))
        with notes_header.canvas.before:
            Color(0.8, 0.4, 0.2, 0.2)
            Rectangle(pos=notes_header.pos, size=notes_header.size)
        notes_header.bind(pos=self._update_rect, size=self._update_rect)
        notes_header.add_widget(Label(
            text='📝 AI NOTES / COMMENTS', bold=True,
            font_size=sp(18), color=(0.8,0.4,0,1)
        ))
        content.add_widget(notes_header)
        
        self.notes_input = TextInput(
            hint_text='Enter AI interpretations, market observations, or any text here...',
            size_hint_y=None, height=dp(80),
            multiline=True
        )
        content.add_widget(self.notes_input)
        
        # ===== GENERATE BUTTON =====
        generate_btn = Button(
            text='🔮 GENERATE MARKET SCAN',
            size_hint_y=None, height=dp(60),
            background_color=(0.2, 0.6, 0.2, 1),
            color=(1,1,1,1), font_size=sp(20), bold=True
        )
        generate_btn.bind(on_press=self.generate_scan)
        content.add_widget(generate_btn)
        
        # ===== RESULT DISPLAY =====
        result_header = BoxLayout(size_hint_y=None, height=dp(40))
        with result_header.canvas.before:
            Color(0.2, 0.6, 0.2, 0.2)
            Rectangle(pos=result_header.pos, size=result_header.size)
        result_header.bind(pos=self._update_rect, size=self._update_rect)
        result_header.add_widget(Label(
            text='📊 MARKET SCAN REPORT', bold=True,
            font_size=sp(18), color=(0,0.6,0,1)
        ))
        content.add_widget(result_header)
        
        self.result_scroll = ScrollView(size_hint=(1, None), height=dp(500), bar_width=dp(10))
        self.result_label = Label(
            text='✨ Enter period details and click GENERATE',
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
            if 'PERIOD' in instance.children[0].text:
                Color(0.2, 0.4, 0.8, 0.2)
            elif 'NOTES' in instance.children[0].text:
                Color(0.8, 0.4, 0.2, 0.2)
            else:
                Color(0.2, 0.6, 0.2, 0.2)
            Rectangle(pos=instance.pos, size=instance.size)
    
    def generate_scan(self, instance):
        """Generate complete market scan report"""
        try:
            self.result_label.text = '⏳ Calculating market scan... Please wait...'
            
            # Get house system key
            house_map = {'Placidus': 'P', 'Whole Sign': 'W', 'Sripati': 'S', 'Campanus': 'C'}
            house_key = house_map.get(self.house_spinner.text, 'P')
            
            # Get dates
            chart1_date = self.chart1_date.text.strip()
            chart2_date = self.chart2_date.text.strip()
            place = self.place_input.text.strip() or 'Mumbai'
            
            # Calculate Chart 1 (9:15 AM)
            chart1_datetime = f"{chart1_date} {self.chart1_time.text}"
            self.chart1_data = self.calculator.calculate_all(
                f"CHART1_{self.session_name.text}",
                chart1_datetime,
                place,
                house_key
            )
            
            # Calculate Chart 2 (3:30 PM)
            chart2_datetime = f"{chart2_date} {self.chart2_time.text}"
            self.chart2_data = self.calculator.calculate_all(
                f"CHART2_{self.session_name.text}",
                chart2_datetime,
                place,
                house_key
            )
            
            # Generate time series (14 snaps)
            self.snaps = self.time_series.generate_series(
                chart1_date,
                chart2_date,
                place,
                house_key
            )
            
            # Replace first and last snaps with exact Chart1/Chart2
            if self.snaps and len(self.snaps) >= 2:
                self.snaps[0]['full_data'] = self.chart1_data
                self.snaps[0]['ascendant'] = self.chart1_data['birth_chart']['ascendant']
                self.snaps[0]['rptable'] = self.chart1_data['rptable']
                self.snaps[0]['datetime'] = chart1_datetime
                
                self.snaps[-1]['full_data'] = self.chart2_data
                self.snaps[-1]['ascendant'] = self.chart2_data['birth_chart']['ascendant']
                self.snaps[-1]['rptable'] = self.chart2_data['rptable']
                self.snaps[-1]['datetime'] = chart2_datetime
            
            # Calculate reference delta
            self.ref_delta = self.delta_calc.calculate_chart_comparison(
                self.chart1_data, self.chart2_data
            )
            
            # Calculate sequential deltas
            self.deltas = self.delta_calc.calculate_sequential_deltas(self.snaps)
            
            # Generate report
            report = self._format_scan_report()
            self.result_label.text = report
            self.save_btn.disabled = False
            
        except Exception as e:
            self.result_label.text = f'❌ ERROR: {str(e)}\n\nCheck dates and try again'
            import traceback
            traceback.print_exc()
    
    def _format_scan_report(self):
        """Format complete market scan report"""
        lines = []
        bc1 = self.chart1_data['birth_chart']
        bc2 = self.chart2_data['birth_chart']
        
        # ===== HEADER =====
        lines.append("=" * 90)
        lines.append(f"📈 NSE MARKET SCAN REPORT - {self.session_name.text}")
        lines.append("=" * 90)
        lines.append("")
        lines.append(f"Period: {self.chart1_date.text} to {self.chart2_date.text}")
        lines.append(f"Place: {self.place_input.text} | House System: {self.house_spinner.text}")
        lines.append(f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M')}")
        lines.append("")
        
        # ===== SECTION 1: CHART 1 (OPENING BASELINE) =====
        lines.append("=" * 90)
        lines.append("📊 CHART 1 - OPENING BASELINE (9:15 AM)")
        lines.append("=" * 90)
        lines.append("")
        
        asc1 = bc1['ascendant']
        lines.append(f"Ascendant: {asc1['sign']} {asc1.get('sign_degree_str', f'{asc1['position_in_sign']:.2f}°')}")
        lines.append("")
        
        # Planets
        lines.append("Planetary Positions:")
        lines.append("-" * 80)
        lines.append(f"{'Planet':<8} {'Sign':<10} {'Degree':<12} {'Nakshatra':<18} {'House':<6} {'Motion'}")
        lines.append("-" * 80)
        for planet in ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']:
            if planet in bc1['planets']:
                p = bc1['planets'][planet]
                motion = "R" if p.get('retrograde', False) else "D"
                deg = p.get('sign_degree_str', f"{p['degree']:.2f}°")
                lines.append(f"{planet:<8} {p['sign']:<10} {deg:<12} {p['nakshatra']:<18} {p.get('house', '?'):<6} {motion}")
        lines.append("")
        
        # RPTable
        lines.append("RPTable House Scores:")
        lines.append("-" * 60)
        for h in range(1, 13):
            if h in self.chart1_data['rptable']:
                score = self.chart1_data['rptable'][h]['score']
                lines.append(f"  House {h:2}: {score:6.2f}%")
        lines.append("")
        
        # ===== SECTION 2: CHART 2 (CLOSING CURRENT) =====
        lines.append("=" * 90)
        lines.append("📊 CHART 2 - CLOSING CURRENT (3:30 PM)")
        lines.append("=" * 90)
        lines.append("")
        
        asc2 = bc2['ascendant']
        lines.append(f"Ascendant: {asc2['sign']} {asc2.get('sign_degree_str', f'{asc2['position_in_sign']:.2f}°')}")
        lines.append("")
        
        # Planets
        lines.append("Planetary Positions:")
        lines.append("-" * 80)
        lines.append(f"{'Planet':<8} {'Sign':<10} {'Degree':<12} {'Nakshatra':<18} {'House':<6} {'Motion'}")
        lines.append("-" * 80)
        for planet in ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']:
            if planet in bc2['planets']:
                p = bc2['planets'][planet]
                motion = "R" if p.get('retrograde', False) else "D"
                deg = p.get('sign_degree_str', f"{p['degree']:.2f}°")
                lines.append(f"{planet:<8} {p['sign']:<10} {deg:<12} {p['nakshatra']:<18} {p.get('house', '?'):<6} {motion}")
        lines.append("")
        
        # RPTable
        lines.append("RPTable House Scores:")
        lines.append("-" * 60)
        for h in range(1, 13):
            if h in self.chart2_data['rptable']:
                score = self.chart2_data['rptable'][h]['score']
                lines.append(f"  House {h:2}: {score:6.2f}%")
        lines.append("")
        
        # ===== SECTION 3: CHART2 vs CHART1 REFERENCE DELTA =====
        lines.append("=" * 90)
        lines.append("📈 CHART 2 vs CHART 1 - REFERENCE DELTA")
        lines.append("=" * 90)
        lines.append("")
        
        for h in range(1, 13):
            c1_score = self.chart1_data['rptable'][h]['score']
            c2_score = self.chart2_data['rptable'][h]['score']
            delta = self.ref_delta['house_deltas'].get(h, c2_score - c1_score)
            sign = "+" if delta > 0 else ""
            lines.append(f"  House {h:2}: {c2_score:6.2f}% - {c1_score:6.2f}% = {sign}{delta:6.2f}%")
        lines.append("")
        
        # ===== SECTION 4: TIME SERIES SNAPS (14 ENTRIES) =====
        lines.append("=" * 90)
        lines.append("⏱️ TIME SERIES SNAPS - 9:15 AM & 3:30 PM DAILY")
        lines.append("=" * 90)
        lines.append("")
        lines.append(f"{'Date':<12} {'Time':<6} {'Ascendant':<16} {'H1':<6} {'H2':<6} {'H3':<6} {'H4':<6} {'H5':<6} {'H6':<6} {'H7':<6} {'H8':<6} {'H9':<6} {'H10':<6} {'H11':<6} {'H12':<6}")
        lines.append("-" * 110)
        
        for snap in self.snaps:
            date = snap['datetime'].split()[0]
            time = snap['datetime'].split()[1] if ' ' in snap['datetime'] else snap.get('time', '')
            asc = snap.get('ascendant', {})
            asc_text = f"{asc.get('sign', '')[:4]} {asc.get('position_in_sign', 0):.0f}°"
            
            row = f"{date:<12} {time:<6} {asc_text:<16}"
            for h in range(1, 13):
                try:
                    score = snap['rptable'][h]['score']
                    row += f"{score:<6.1f}"
                except:
                    row += f"{0.0:<6.1f}"
            lines.append(row)
        lines.append("")
        
        # ===== SECTION 5: DELTA SEQUENCE (13 COMPARISONS) =====
        lines.append("=" * 90)
        lines.append("🔄 DELTA SEQUENCE - SEQUENTIAL CHANGES")
        lines.append("=" * 90)
        lines.append("")
        
        for i, delta in enumerate(self.deltas):
            lines.append(f"From {delta['from_datetime']} to {delta['to_datetime']}:")
            delta_row = "  "
            for h in range(1, 13):
                d = delta['house_deltas'].get(h, 0)
                sign = "+" if d > 0 else ""
                delta_row += f"H{h}:{sign}{d:.1f}% "
                if h % 4 == 0:
                    delta_row += "\n  "
            lines.append(delta_row)
            lines.append("")
        
        # ===== SECTION 6: USER NOTES =====
        lines.append("=" * 90)
        lines.append("📝 AI NOTES / COMMENTS")
        lines.append("=" * 90)
        lines.append("")
        
        if self.notes_input.text.strip():
            lines.append(self.notes_input.text.strip())
        else:
            lines.append("[No notes added]")
        lines.append("")
        
        # ===== FOOTER =====
        lines.append("=" * 90)
        lines.append(f"Report generated by NSE Market Scanner")
        lines.append(f"Total Snaps: {len(self.snaps)} | Total Deltas: {len(self.deltas)}")
        lines.append("=" * 90)
        
        return "\n".join(lines)
    
    def save_report(self, instance):
        """Save report to file"""
        if not self.snaps:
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
        session = self.session_name.text.strip().replace(' ', '_') or 'Market'
        filename = f"MarketScan_{session}_{timestamp}.txt"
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
    MarketScannerApp().run()