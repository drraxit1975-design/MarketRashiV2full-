"""
RASHI ROTATION - 30° Equal House, Pure Array Shift
O(1) operation per rotation - INSTANT results
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import SIGNS

class RashiRotator:
    """
    Simple array rotation - 30° equal houses
    Treat like rotating a wheel, scores move with signs
    """
    
    def __init__(self):
        self.signs = SIGNS
    
    def rotate_frozen_snap(self, frozen_snap, selected_rashi):
        """
        Rotate ONE frozen snap to selected Rashi perspective
        Pure array manipulation - MILLISECONDS operation
        """
        try:
            selected_index = self.signs.index(selected_rashi)
        except ValueError:
            print(f"⚠️ Invalid rashi: {selected_rashi}, defaulting to Aries")
            selected_index = 0
            selected_rashi = 'Aries'
        
        rotated = {}
        
        # House 1 = selected_rashi, House 2 = next sign, etc.
        for house_num in range(1, 13):
            sign_index = (selected_index + house_num - 1) % 12
            sign = self.signs[sign_index]
            
            if sign in frozen_snap['frozen_rptable']:
                rotated[house_num] = {
                    'score': frozen_snap['frozen_rptable'][sign]['score'],
                    'sign': sign,
                    'visual_ascendant': f"{selected_rashi} 0°",  # Equal house convention
                    'original_datetime': frozen_snap['snap_ref'],
                    'selected_rashi': selected_rashi
                }
            else:
                # Fallback - should never happen with complete data
                rotated[house_num] = {
                    'score': 50.0,
                    'sign': sign,
                    'visual_ascendant': f"{selected_rashi} 0°",
                    'note': 'Default value'
                }
        
        return rotated
    
    def rotate_entire_series(self, frozen_series, selected_rashi):
        """
        Rotate ALL snaps for one Rashi
        Returns: List of rotated RPTables (14 snaps)
        """
        print(f"\n🔄 Rotating {len(frozen_series)} snaps to {selected_rashi} perspective...")
        
        rotated_series = []
        for frozen_snap in frozen_series:
            rotated_snap = self.rotate_frozen_snap(frozen_snap, selected_rashi)
            rotated_series.append({
                'datetime': frozen_snap['snap_ref'],
                'rptable': rotated_snap,
                'selected_rashi': selected_rashi,
                'visual_ascendant': f"{selected_rashi} 0°"
            })
        
        print(f"✅ Generated {len(rotated_series)} rotated snaps for {selected_rashi}")
        return rotated_series
    
    def rotate_all_rashis(self, frozen_series):
        """
        Rotate ALL 12 Rashis for Export All feature
        Returns: Dictionary of 12 Rashi × 14 snaps
        """
        print(f"\n🔄🔄 Rotating ALL 12 Rashis for Export All...")
        
        all_rotated = {}
        for rashi in self.signs:
            all_rotated[rashi] = self.rotate_entire_series(frozen_series, rashi)
        
        print(f"✅ Generated 12 Rashi perspectives × {len(frozen_series)} snaps")
        return all_rotated