"""
FREEZE default RPTable as Whole Sign reference image
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import SIGNS

class RPTableFreezer:
    """
    Convert any house system's RPTable to Whole Sign reference
    FREEZE it for rotation - O(1) array operations later
    """
    
    def __init__(self):
        self.signs = SIGNS
    
    def freeze_snap(self, snap_data):
        """
        Take one snap's RPTable and freeze it by sign
        Returns: Dictionary mapping sign -> score
        """
        ascendant_sign = snap_data['ascendant']['sign']
        
        # Handle degree string format
        if isinstance(ascendant_sign, dict):
            ascendant_sign = ascendant_sign.get('sign', 'Aries')
        
        try:
            asc_index = self.signs.index(ascendant_sign)
        except ValueError:
            print(f"⚠️ Unknown sign: {ascendant_sign}, defaulting to Aries")
            asc_index = 0
        
        frozen = {}
        
        # Map each house's score to its sign (Whole Sign concept)
        for house_num, house_data in snap_data['rptable'].items():
            house_num = int(house_num)
            sign_index = (asc_index + house_num - 1) % 12
            sign = self.signs[sign_index]
            
            frozen[sign] = {
                'score': house_data['score'],
                'original_house': house_num,
                'original_ascendant': ascendant_sign,
                'datetime': snap_data['datetime']
            }
        
        return {
            'ascendant_sign': ascendant_sign,
            'frozen_rptable': frozen,
            'snap_ref': snap_data['datetime']
        }
    
    def freeze_series(self, snaps):
        """
        Freeze ALL snaps in a time series
        Returns: List of frozen snapshots
        """
        print(f"\n❄️ Freezing {len(snaps)} snaps as Whole Sign reference...")
        frozen_series = []
        
        for snap in snaps:
            frozen_series.append(self.freeze_snap(snap))
        
        print(f"✅ Frozen {len(frozen_series)} snaps ready for rotation")
        return frozen_series