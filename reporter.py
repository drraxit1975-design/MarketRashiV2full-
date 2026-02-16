"""
SINGLE TXT FILE REPORTER - With ALL sections
User header support - MANDATORY Chart1/Chart2 reference
ANDROID COMPATIBLE - Saves to Internal Storage/nse_reports/
FULLY FIXED - Shows ACTUAL user times instead of hardcoded 9:15/3:30
"""
import os
import sys
from datetime import datetime
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import SIGNS, EXPORT_DIR

class TXTReporter:
    """
    Generate SINGLE TXT file with:
    - User header (any text)
    - Chart1 & Chart2 full details (MANDATORY)
    - Chart2 vs Chart1 delta (MANDATORY)
    - Default mode time series + deltas
    - Single Rashi mode (full series)
    - Export All (12 Rashis summary)
    """
    
    def __init__(self):
        self.signs = SIGNS
    
    def generate_report(self, 
                       chart1_data,
                       chart2_data,
                       chart2_vs_ch1_delta,
                       default_snaps=None,
                       default_deltas=None,
                       selected_rashi_series=None,
                       all_rashi_rotated=None,
                       all_rashi_summaries=None,
                       mode="default",
                       selected_rashi=None,
                       user_header=""):
        
        report = []
        
        # === USER HEADER - ANY TEXT, ANY LENGTH ===
        if user_header and user_header.strip():
            report.append(user_header.strip())
            report.append("─" * len(user_header.strip()))
            report.append("")
        
        # === MANDATORY SECTION 0: REFERENCE CHARTS - ALWAYS INCLUDED ===
        report.append("=" * 80)
        report.append("SECTION 0: REFERENCE CHARTS - MANDATORY BASELINE")
        report.append("=" * 80)
        report.append("")
        
        # Chart 1 - FULL DETAILS with ACTUAL TIME
        chart1_datetime = self._safe_get_datetime(chart1_data, "Chart 1")
        chart1_time = self._extract_time_from_datetime(chart1_datetime)
        report.append(f"CHART 1 (Starting Point - {chart1_time}): {chart1_datetime}")
        report.append("-" * 70)
        report.append(self._format_full_chart(chart1_data))
        report.append("")
        
        # Chart 2 - FULL DETAILS with ACTUAL TIME
        chart2_datetime = self._safe_get_datetime(chart2_data, "Chart 2")
        chart2_time = self._extract_time_from_datetime(chart2_datetime)
        report.append(f"CHART 2 (Ending Point - {chart2_time}): {chart2_datetime}")
        report.append("-" * 70)
        report.append(self._format_full_chart(chart2_data))
        report.append("")
        
        # Chart2 vs Chart1 - MANDATORY REFERENCE DELTA
        report.append("CHART 2 vs CHART 1 - REFERENCE DELTA")
        report.append("-" * 70)
        report.append(self._format_chart_delta(chart2_vs_ch1_delta))
        report.append("")
        report.append("=" * 80)
        report.append("")
        
        # === MODE-SPECIFIC SECTIONS ===
        if mode == "default" and default_snaps and default_deltas:
            report.append(self._format_default_section(default_snaps, default_deltas))
        
        elif mode == "rashi" and selected_rashi_series and selected_rashi:
            report.append(self._format_rashi_section(selected_rashi_series, selected_rashi))
        
        elif mode == "export_all" and all_rashi_rotated and all_rashi_summaries:
            report.append(self._format_export_all_section(all_rashi_rotated, all_rashi_summaries))
        
        # Save to file
        filename = self._save_report(report, mode, selected_rashi, user_header)
        
        return "\n".join(report), filename
    
    def _safe_get_datetime(self, chart_data, chart_name="Chart"):
        """Safely extract datetime from various possible structures"""
        try:
            # Try different possible key paths
            if 'birth_data' in chart_data and 'datetime' in chart_data['birth_data']:
                return chart_data['birth_data']['datetime']
            elif 'client_info' in chart_data and 'birth_datetime' in chart_data['client_info']:
                return chart_data['client_info']['birth_datetime']
            elif 'birth_datetime' in chart_data:
                return chart_data['birth_datetime']
            elif 'datetime' in chart_data:
                return chart_data['datetime']
            else:
                return f"{chart_name} datetime not found"
        except:
            return f"{chart_name} datetime error"
    
    def _extract_time_from_datetime(self, datetime_str):
        """Extract time part from datetime string (e.g., '15-02-2026 07:18' -> '07:18')"""
        try:
            if ' ' in datetime_str:
                return datetime_str.split(' ')[1]
            return datetime_str
        except:
            return "Unknown"
    
    def _format_full_chart(self, chart_data):
        """Format complete chart data - SAFE with error handling"""
        lines = []
        
        try:
            # ===== SAFELY NAVIGATE TO BIRTH_CHART =====
            if 'birth_chart' in chart_data:
                birth_chart = chart_data['birth_chart']
            else:
                birth_chart = chart_data  # Maybe chart_data IS the birth_chart
            
            # ===== ASCENDANT =====
            if 'ascendant' in birth_chart:
                asc = birth_chart['ascendant']
                asc_sign = asc.get('sign', 'Unknown')
                asc_deg = asc.get('sign_degree_str', f"{asc.get('position_in_sign', 0):.2f}°")
                lines.append(f"Ascendant: {asc_sign} {asc_deg}")
            else:
                lines.append("Ascendant: Not available")
            
            # ===== AYANAMSA =====
            if 'ayanamsa' in birth_chart:
                lines.append(f"Ayanamsa: {birth_chart['ayanamsa']:.6f}° (Lahiri)")
            
            # ===== JULIAN DAY =====
            if 'jd' in birth_chart:
                lines.append(f"Julian Day: {birth_chart['jd']:.8f}")
            
            # ===== HOUSE SYSTEM =====
            if 'birth_data' in chart_data and 'house_system' in chart_data['birth_data']:
                lines.append(f"House System: {chart_data['birth_data']['house_system']}")
            elif 'house_system' in chart_data:
                lines.append(f"House System: {chart_data['house_system']}")
            
            lines.append("")
            
            # ===== PLANETARY POSITIONS =====
            lines.append("Planetary Positions:")
            lines.append("Planet    Sign       Degree     Nakshatra           Pada  House  Motion")
            lines.append("-" * 75)
            
            if 'planets' in birth_chart:
                planets = birth_chart['planets']
                for planet in ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']:
                    if planet in planets:
                        p = planets[planet]
                        motion = "R" if p.get('retrograde', False) else "D"
                        deg_str = p.get('sign_degree_str', f"{p.get('degree', 0):.2f}°")
                        nak = p.get('nakshatra', 'Unknown')
                        pada = p.get('pada', 1)
                        house = p.get('house', '?')
                        lines.append(f"{planet:8} {p.get('sign', 'Unknown'):10} {deg_str:12} {nak:18} {pada:4}   {house:4}     {motion}")
            
            lines.append("")
            
            # ===== RPTABLE HOUSE SCORES =====
            lines.append("RPTable House Scores:")
            if 'rptable' in chart_data:
                rptable = chart_data['rptable']
                for house in range(1, 13):
                    if house in rptable:
                        score = rptable[house].get('score', 0)
                        lines.append(f"  House {house:2}: {score:6.2f}%")
            else:
                lines.append("  RPTable not available")
            
        except Exception as e:
            lines.append(f"[Error formatting chart: {str(e)}]")
        
        return "\n".join(lines)
    
    def _format_chart_delta(self, delta_data):
        """Format Chart2 vs Chart1 delta - FULLY FIXED"""
        lines = []
        lines.append("RPTable Comparison:")
        
        if not delta_data:
            lines.append("  Delta data not available")
            return "\n".join(lines)
        
        for house in range(1, 13):
            try:
                # Safely get scores
                chart1_rptable = delta_data.get('chart1_rptable', {})
                chart2_rptable = delta_data.get('chart2_rptable', {})
                
                c1_house = chart1_rptable.get(house, {})
                c2_house = chart2_rptable.get(house, {})
                
                c1_score = c1_house.get('score', 0) if isinstance(c1_house, dict) else 0
                c2_score = c2_house.get('score', 0) if isinstance(c2_house, dict) else 0
                
                house_deltas = delta_data.get('house_deltas', {})
                delta = house_deltas.get(house, c2_score - c1_score)
                
                sign = "+" if delta > 0 else ""
                lines.append(f"  House {house:2}: {c2_score:6.2f}% - {c1_score:6.2f}% = {sign}{delta:6.2f}%")
            except:
                lines.append(f"  House {house:2}: [Data unavailable]")
        
        lines.append("")
        lines.append("Planetary Positions Comparison:")
        
        # Safely get planets
        chart1_planets = delta_data.get('chart1_planets', {})
        chart2_planets = delta_data.get('chart2_planets', {})
        
        for planet in ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu']:
            if planet in chart1_planets and planet in chart2_planets:
                try:
                    p1 = chart1_planets[planet]
                    p2 = chart2_planets[planet]
                    
                    deg1 = p1.get('sign_degree_str', f"{p1.get('degree', 0):.2f}°")
                    deg2 = p2.get('sign_degree_str', f"{p2.get('degree', 0):.2f}°")
                    
                    sign1 = p1.get('sign', 'Unknown')
                    sign2 = p2.get('sign', 'Unknown')
                    
                    retro1 = p1.get('retrograde', False)
                    retro2 = p2.get('retrograde', False)
                    
                    if retro1 != retro2:
                        motion = f"{'R→D' if retro1 else 'D→R'}"
                    else:
                        motion = "R" if retro1 else "D"
                    
                    lines.append(f"  {planet:8}: {sign1:10} {deg1:12} → {sign2:10} {deg2:12} [{motion}]")
                except:
                    lines.append(f"  {planet:8}: [Comparison error]")
        
        return "\n".join(lines)
    
    def _format_time_series_table(self, snaps, title):
        """Format RPTable time series as table"""
        lines = []
        lines.append(title)
        lines.append("-" * 95)
        lines.append("Date       Time   Visual Asc    H1    H2    H3    H4    H5    H6    H7    H8    H9    H10   H11   H12")
        lines.append("-" * 95)
        
        for snap in snaps:
            datetime_str = snap.get('datetime', '')
            date = datetime_str.split()[0] if ' ' in datetime_str else snap.get('date', '')
            time = datetime_str.split()[1] if ' ' in datetime_str else snap.get('time', '')
            
            # Get visual ascendant
            if 'visual_ascendant' in snap:
                vis_asc = snap['visual_ascendant']
            else:
                asc = snap.get('ascendant', {})
                if isinstance(asc, dict):
                    asc_sign = asc.get('sign', '')
                    asc_deg = asc.get('position_in_sign', 0)
                    vis_asc = f"{asc_sign} {asc_deg:.1f}°"
                else:
                    vis_asc = "Unknown"
            
            row = f"{date} {time}  {vis_asc:14}"
            
            for h in range(1, 13):
                try:
                    score = snap['rptable'][h]['score']
                    row += f" {score:5.1f}"
                except:
                    row += "  0.0"
            
            lines.append(row)
        
        return "\n".join(lines)
    
    def _format_delta_sequence(self, deltas):
        """Format sequential deltas"""
        if not deltas:
            return "No delta data available"
        
        lines = []
        lines.append("DELTA SEQUENCE (Sequential Comparisons)")
        lines.append("-" * 80)
        
        for delta in deltas:
            from_dt = delta.get('from_datetime', 'Unknown')
            to_dt = delta.get('to_datetime', 'Unknown')
            lines.append(f"From {from_dt} to {to_dt}:")
            
            delta_row = "  "
            house_deltas = delta.get('house_deltas', {})
            for h in range(1, 13):
                d = house_deltas.get(h, 0)
                sign = "+" if d > 0 else ""
                delta_row += f"H{h}:{sign}{d:.1f}% "
                if h % 4 == 0:
                    delta_row += "\n  "
            lines.append(delta_row)
            lines.append("")
        
        return "\n".join(lines)
    
    def _format_default_section(self, snaps, deltas):
        """Format Default Mode section"""
        lines = []
        lines.append("=" * 80)
        lines.append("SECTION A: DEFAULT MODE - TIME SERIES ANALYSIS")
        lines.append("=" * 80)
        lines.append("")
        lines.append(self._format_time_series_table(snaps, "DEFAULT TIME SERIES SNAPS"))
        lines.append("")
        lines.append(self._format_delta_sequence(deltas))
        return "\n".join(lines)
    
    def _format_rashi_section(self, rotated_series, selected_rashi):
        """Format Single Rashi Mode section"""
        lines = []
        lines.append("=" * 80)
        lines.append(f"SECTION B: RASHI MODE - {selected_rashi.upper()} SELECTED")
        lines.append("=" * 80)
        lines.append("")
        lines.append("[NOTE: Rotated view with equal 30° houses from frozen Whole Sign reference]")
        lines.append("")
        
        lines.append(self._format_time_series_table(
            rotated_series, 
            f"{selected_rashi.upper()} ROTATED TIME SERIES ({len(rotated_series)} snaps)"
        ))
        lines.append("")
        
        from core.delta import DeltaCalculator
        delta_calc = DeltaCalculator()
        rotated_deltas = delta_calc.calculate_sequential_deltas(rotated_series)
        lines.append(self._format_delta_sequence(rotated_deltas))
        
        first_last = delta_calc.calculate_first_last_delta(rotated_series)
        if first_last:
            lines.append(f"{selected_rashi.upper()}: FIRST vs LAST SNAP DELTA")
            lines.append("-" * 50)
            for h in range(1, 13):
                delta = first_last['deltas'].get(h, 0)
                sign = "+" if delta > 0 else ""
                first_score = first_last['first_scores'].get(h, 0)
                last_score = first_last['last_scores'].get(h, 0)
                lines.append(f"  House {h:2}: {first_score:6.2f}% → {last_score:6.2f}% = {sign}{delta:6.2f}%")
        
        return "\n".join(lines)
    
    def _format_export_all_section(self, all_rashi_rotated, all_rashi_summaries):
        """Format Export All - 12 Rashis summary"""
        lines = []
        lines.append("=" * 80)
        lines.append("SECTION C: EXPORT ALL - ALL 12 RASHI PERSPECTIVES")
        lines.append("=" * 80)
        lines.append("")
        lines.append("[SUMMARY: First Snap vs Last Snap Delta for Each Rashi]")
        lines.append("")
        
        for rashi in self.signs:
            if rashi in all_rashi_summaries:
                summary = all_rashi_summaries[rashi]
                if summary:
                    lines.append(f"{rashi.upper()} SUMMARY")
                    lines.append("-" * 40)
                    lines.append(f"  First snap ({summary.get('first_datetime', 'Unknown')}): {summary.get('first_scores', {}).get(1, 0):6.2f}%")
                    lines.append(f"  Last snap  ({summary.get('last_datetime', 'Unknown')}): {summary.get('last_scores', {}).get(1, 0):6.2f}%")
                    lines.append(f"  Delta: {summary.get('deltas', {}).get(1, 0):+6.2f}%")
                    lines.append("")
        
        lines.append("=" * 80)
        lines.append("END OF REPORT")
        lines.append("=" * 80)
        
        return "\n".join(lines)
    
    def _save_report(self, report_lines, mode, selected_rashi=None, user_header=""):
        """Save report to Android external storage or local folder"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # === ANDROID STORAGE PATH FIX - FULLY AUTOMATIC ===
        from kivy.utils import platform
        
        if platform == 'android':
            try:
                # Try external storage first
                from android.storage import primary_external_storage_path
                base_path = primary_external_storage_path()
                EXPORT_DIR = os.path.join(base_path, 'nse_reports')
                print(f"📱 Using external storage: {EXPORT_DIR}")
            except:
                try:
                    # Fallback to app private external storage
                    from android import mActivity
                    context = mActivity.getApplicationContext()
                    EXPORT_DIR = context.getExternalFilesDir(None).getAbsolutePath()
                    print(f"📱 Using app external storage: {EXPORT_DIR}")
                except:
                    # Final fallback - app private storage
                    from android import mActivity
                    context = mActivity.getApplicationContext()
                    EXPORT_DIR = context.getFilesDir().getAbsolutePath()
                    print(f"📱 Using app private storage: {EXPORT_DIR}")
        else:
            # Desktop/PC
            EXPORT_DIR = 'exports'
            print(f"💻 Using local folder: {EXPORT_DIR}")
        
        # Create directory if not exists
        if not os.path.exists(EXPORT_DIR):
            os.makedirs(EXPORT_DIR)
            print(f"📁 Created directory: {EXPORT_DIR}")
        
        # Generate filename
        if mode == "default":
            filename = f"NSE_Default_{timestamp}.txt"
        elif mode == "rashi" and selected_rashi:
            filename = f"NSE_{selected_rashi}_{timestamp}.txt"
        elif mode == "export_all":
            filename = f"NSE_ALL12_RASHIS_{timestamp}.txt"
        else:
            filename = f"NSE_Report_{timestamp}.txt"
        
        filepath = os.path.join(EXPORT_DIR, filename)
        
        # Save file
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write("\n".join(report_lines))
            print(f"✅ Report saved: {filepath}")
        except Exception as e:
            print(f"❌ Error saving report: {e}")
            # Fallback to current directory
            filepath = filename
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write("\n".join(report_lines))
            print(f"✅ Report saved locally: {filepath}")
        
        return filepath