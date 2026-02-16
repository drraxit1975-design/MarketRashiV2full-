"""
DELTA CALCULATIONS - Sequential, Reference, and Summary Deltas
COMPLETELY FIXED - Handles ALL data structures from vedic_calculator.py
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class DeltaCalculator:
    """
    Calculate all required deltas:
    1. Chart2 vs Chart1 - MANDATORY reference delta
    2. Sequential deltas - for time series
    3. First vs Last delta - for Rashi summaries
    """
    
    def calculate_chart_comparison(self, chart1_data, chart2_data):
        """
        Chart2 vs Chart1 - MANDATORY for EVERY report
        FIXED: Universal key access - works with ANY structure
        """
        print("🔍 Calculating Chart2 vs Chart1 delta...")
        
        # ===== SAFELY GET DATETIME STRINGS =====
        chart1_dt = "Unknown"
        chart2_dt = "Unknown"
        
        # Chart 1 datetime
        if 'client_info' in chart1_data and 'birth_datetime' in chart1_data['client_info']:
            chart1_dt = chart1_data['client_info']['birth_datetime']
        elif 'birth_data' in chart1_data and 'datetime' in chart1_data['birth_data']:
            chart1_dt = chart1_data['birth_data']['datetime']
        elif 'birth_datetime' in chart1_data:
            chart1_dt = chart1_data['birth_datetime']
        
        # Chart 2 datetime
        if 'client_info' in chart2_data and 'birth_datetime' in chart2_data['client_info']:
            chart2_dt = chart2_data['client_info']['birth_datetime']
        elif 'birth_data' in chart2_data and 'datetime' in chart2_data['birth_data']:
            chart2_dt = chart2_data['birth_data']['datetime']
        elif 'birth_datetime' in chart2_data:
            chart2_dt = chart2_data['birth_datetime']
        
        # ===== SAFELY GET RPTABLE =====
        chart1_rptable = chart1_data.get('rptable', {})
        chart2_rptable = chart2_data.get('rptable', {})
        
        # ===== SAFELY GET PLANETS =====
        chart1_planets = {}
        chart2_planets = {}
        
        if 'birth_chart' in chart1_data and 'planets' in chart1_data['birth_chart']:
            chart1_planets = chart1_data['birth_chart']['planets']
        elif 'planets' in chart1_data:
            chart1_planets = chart1_data['planets']
            
        if 'birth_chart' in chart2_data and 'planets' in chart2_data['birth_chart']:
            chart2_planets = chart2_data['birth_chart']['planets']
        elif 'planets' in chart2_data:
            chart2_planets = chart2_data['planets']
        
        # ===== SAFELY GET ASCENDANT =====
        chart1_asc = {}
        chart2_asc = {}
        
        if 'birth_chart' in chart1_data and 'ascendant' in chart1_data['birth_chart']:
            chart1_asc = chart1_data['birth_chart']['ascendant']
        elif 'ascendant' in chart1_data:
            chart1_asc = chart1_data['ascendant']
            
        if 'birth_chart' in chart2_data and 'ascendant' in chart2_data['birth_chart']:
            chart2_asc = chart2_data['birth_chart']['ascendant']
        elif 'ascendant' in chart2_data:
            chart2_asc = chart2_data['ascendant']
        
        # ===== BUILD COMPARISON OBJECT =====
        comparison = {
            'chart1_datetime': chart1_dt,
            'chart2_datetime': chart2_dt,
            'chart1_rptable': chart1_rptable,
            'chart2_rptable': chart2_rptable,
            'chart1_planets': chart1_planets,
            'chart2_planets': chart2_planets,
            'chart1_ascendant': chart1_asc,
            'chart2_ascendant': chart2_asc,
            'house_deltas': {}
        }
        
        # Calculate RPTable deltas for each house
        for house in range(1, 13):
            try:
                c1_score = chart1_rptable.get(house, {}).get('score', 0)
                c2_score = chart2_rptable.get(house, {}).get('score', 0)
                comparison['house_deltas'][house] = round(c2_score - c1_score, 2)
            except:
                comparison['house_deltas'][house] = 0.0
        
        print(f"✅ Delta calculated: {chart1_dt} vs {chart2_dt}")
        return comparison
    
    def calculate_sequential_deltas(self, rptable_series):
        """
        Compare each snap with previous snap
        Returns: List of deltas (n-1 comparisons)
        """
        if not rptable_series or len(rptable_series) < 2:
            return []
        
        deltas = []
        
        for i in range(1, len(rptable_series)):
            current = rptable_series[i]
            previous = rptable_series[i-1]
            
            delta = {
                'from_datetime': previous.get('datetime', 'Unknown'),
                'to_datetime': current.get('datetime', 'Unknown'),
                'house_deltas': {}
            }
            
            # Calculate delta for each house
            for house in range(1, 13):
                try:
                    curr_score = current['rptable'].get(house, {}).get('score', 0)
                    prev_score = previous['rptable'].get(house, {}).get('score', 0)
                    delta['house_deltas'][house] = round(curr_score - prev_score, 2)
                except:
                    delta['house_deltas'][house] = 0.0
            
            deltas.append(delta)
        
        return deltas
    
    def calculate_first_last_delta(self, rptable_series):
        """
        Compare last snap vs first snap
        Used for Rashi summaries in Export All
        """
        if not rptable_series or len(rptable_series) < 2:
            return None
        
        first = rptable_series[0]
        last = rptable_series[-1]
        
        deltas = {}
        first_scores = {}
        last_scores = {}
        
        for house in range(1, 13):
            try:
                first_score = first['rptable'].get(house, {}).get('score', 0)
                last_score = last['rptable'].get(house, {}).get('score', 0)
                first_scores[house] = first_score
                last_scores[house] = last_score
                deltas[house] = round(last_score - first_score, 2)
            except:
                first_scores[house] = 0.0
                last_scores[house] = 0.0
                deltas[house] = 0.0
        
        return {
            'first_datetime': first.get('datetime', 'Unknown'),
            'last_datetime': last.get('datetime', 'Unknown'),
            'first_scores': first_scores,
            'last_scores': last_scores,
            'deltas': deltas
        }