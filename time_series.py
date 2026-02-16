"""
Generate time series of user-defined morning and evening snaps
Now accepts custom times from GUI
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import datetime, timedelta
from vedic_calculator import RPPyAICalculator
from config import DEFAULT_PLACE, DEFAULT_MORNING, DEFAULT_EVENING

class TimeSeriesGenerator:
    """Generate snaps for each day × 2 times (user-defined)"""
    
    def __init__(self):
        self.calculator = RPPyAICalculator()
    
    def generate_series(self, start_date, end_date, place=DEFAULT_PLACE, house_system='P', 
                        morning_time=None, evening_time=None):
        """
        Generate snaps for each day between start and end date
        start_date: String in format "DD-MM-YYYY" (no time)
        end_date: String in format "DD-MM-YYYY" (no time)
        morning_time: Time string in format "HH:MM" (e.g., "09:15")
        evening_time: Time string in format "HH:MM" (e.g., "15:30")
        Returns: List of snapshots with full chart data
        """
        
        # Use provided times or fall back to defaults
        use_morning = morning_time if morning_time else DEFAULT_MORNING
        use_evening = evening_time if evening_time else DEFAULT_EVENING
        
        print(f"\n📊 Generating time series from {start_date} to {end_date}")
        print(f"   Morning snap time: {use_morning}")
        print(f"   Evening snap time: {use_evening}")
        print("-" * 50)
        
        snaps = []
        
        # Parse dates - handle both DD-MM-YYYY and YYYY-MM-DD
        try:
            current = datetime.strptime(start_date, "%d-%m-%Y")
            end = datetime.strptime(end_date, "%d-%m-%Y")
        except:
            try:
                current = datetime.strptime(start_date, "%Y-%m-%d")
                end = datetime.strptime(end_date, "%Y-%m-%d")
                # Convert to DD-MM-YYYY for consistency
                start_date = current.strftime("%d-%m-%Y")
                end_date = end.strftime("%d-%m-%Y")
            except Exception as e:
                print(f"❌ Date format error: {e}")
                print(f"   Expected: DD-MM-YYYY or YYYY-MM-DD")
                print(f"   Got: start={start_date}, end={end_date}")
                return []
        
        day_count = 0
        while current <= end:
            date_str = current.strftime("%d-%m-%Y")
            
            # ===== MORNING SNAP (user-defined time) =====
            morning_datetime = f"{date_str} {use_morning}"
            print(f"  Calculating {morning_datetime}...")
            try:
                morning_data = self.calculator.calculate_all(
                    "NSE", 
                    morning_datetime,
                    place, 
                    house_system
                )
                snaps.append({
                    'date': date_str,
                    'time': use_morning,
                    'datetime': morning_datetime,
                    'ascendant': morning_data['birth_chart']['ascendant'],
                    'rptable': morning_data['rptable'],
                    'planets': morning_data['birth_chart']['planets'],
                    'full_data': morning_data,
                    'is_chart1': (day_count == 0),  # First day, morning snap is Chart1
                    'is_chart2': False
                })
                print(f"    ✅ Ascendant: {morning_data['birth_chart']['ascendant']['sign']}")
            except Exception as e:
                print(f"    ❌ Error: {e}")
                continue
            
            # ===== EVENING SNAP (user-defined time) =====
            evening_datetime = f"{date_str} {use_evening}"
            print(f"  Calculating {evening_datetime}...")
            try:
                evening_data = self.calculator.calculate_all(
                    "NSE",
                    evening_datetime,
                    place, 
                    house_system
                )
                snaps.append({
                    'date': date_str,
                    'time': use_evening,
                    'datetime': evening_datetime,
                    'ascendant': evening_data['birth_chart']['ascendant'],
                    'rptable': evening_data['rptable'],
                    'planets': evening_data['birth_chart']['planets'],
                    'full_data': evening_data,
                    'is_chart1': False,
                    'is_chart2': (day_count == 0 and current == end)  # Last day, evening snap is Chart2
                })
                print(f"    ✅ Ascendant: {evening_data['birth_chart']['ascendant']['sign']}")
            except Exception as e:
                print(f"    ❌ Error: {e}")
                continue
            
            current += timedelta(days=1)
            day_count += 1
        
        # Mark first and last snaps explicitly
        if snaps:
            snaps[0]['is_chart1'] = True  # First snap is Chart1 (morning of first day)
            snaps[-1]['is_chart2'] = True  # Last snap is Chart2 (evening of last day)
            
            print(f"\n✅ Generated {len(snaps)} snaps ({len(snaps)//2} days)")
            print(f"   Chart1: {snaps[0]['datetime']}")
            print(f"   Chart2: {snaps[-1]['datetime']}")
            print(f"   Morning time used: {use_morning}")
            print(f"   Evening time used: {use_evening}")
        else:
            print(f"❌ No snaps generated!")
        
        return snaps