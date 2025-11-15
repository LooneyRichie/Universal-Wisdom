#!/usr/bin/env python3
"""
Test Grimoire Detection and Analysis
"""

from pathlib import Path
import re

def test_grimoire_detection():
    """Test the grimoire detection capabilities"""
    print("🔮 TESTING GRIMOIRE DETECTION...")
    print("=" * 60)
    
    # Check what PDF files we have
    current_dir = Path(".")
    pdf_files = list(current_dir.glob("*.pdf"))
    
    print(f"📚 Total PDFs found: {len(pdf_files)}")
    
    # Grimoire patterns to detect
    grimoire_patterns = {
        'grand_grimoire': ['grand grimoire', 'grand grimore', 'red dragon'],
        'lesser_key_of_solomon': ['lesser key', 'goetia', 'solomon'],
        'grimoirium_verum': ['grimoirium verum', 'true grimoire'],
        'picatrix': ['picatrix', 'ghayat'],
        'necronomicon': ['necronomicon', 'cthulhu', 'lovecraft'],
        'forbidden_knowledge': ['forbidden knowledge', 'dangerous']
    }
    
    detected_grimoires = []
    
    print(f"\n🖤 GRIMOIRE DETECTION RESULTS:")
    for pdf_file in pdf_files:
        filename_lower = pdf_file.name.lower()
        
        # Check for grimoire patterns in filename
        for grimoire_type, patterns in grimoire_patterns.items():
            if any(pattern in filename_lower for pattern in patterns):
                detected_grimoires.append({
                    'file': pdf_file.name,
                    'type': grimoire_type,
                    'classification': '🖤 BLACK MAGIC GRIMOIRE'
                })
                print(f"   ⚫ {pdf_file.name} → {grimoire_type.upper()}")
                break
        else:
            # Check if it might be occult/esoteric
            occult_keywords = ['magic', 'occult', 'esoteric', 'mystical', 'secret', 'hermetic']
            if any(keyword in filename_lower for keyword in occult_keywords):
                print(f"   🔮 {pdf_file.name} → OCCULT/ESOTERIC")
            else:
                print(f"   📖 {pdf_file.name} → GENERAL WISDOM")
    
    print(f"\n📊 SUMMARY:")
    print(f"   🖤 Grimoires Detected: {len(detected_grimoires)}")
    print(f"   📖 Other Texts: {len(pdf_files) - len(detected_grimoires)}")
    
    if detected_grimoires:
        print(f"\n⚠️  GRIMOIRE CLASSIFICATIONS:")
        for grimoire in detected_grimoires:
            print(f"   • {grimoire['file']} ({grimoire['type']})")
    
    return detected_grimoires

def test_demon_name_extraction():
    """Test demon name extraction"""
    print(f"\n👹 TESTING DEMON NAME EXTRACTION...")
    
    # Sample grimoire text
    test_text = """
    The Grand Grimoire contains the names of powerful demons including Lucifer, 
    the supreme ruler, Astaroth the great duke, and Belial the mighty king.
    Also mentioned are Paimon, Buer, and the terrible Asmodeus.
    The 72 demons of the Goetia include Bael, Agares, and Vassago.
    """
    
    # Known demon names from grimoires
    known_demons = [
        'lucifer', 'satan', 'belial', 'leviathan', 'asmodeus', 'belphegor', 'mammon',
        'astaroth', 'baal', 'paimon', 'vine', 'buer', 'gusion', 'sitri', 'beleth'
    ]
    
    demons_found = []
    text_lower = test_text.lower()
    
    for demon in known_demons:
        if demon in text_lower:
            demons_found.append(demon.title())
    
    print(f"   Text sample: '{test_text[:100]}...'")
    print(f"   Demons detected: {demons_found}")
    print(f"   Total found: {len(demons_found)}")

if __name__ == "__main__":
    print("🔬 GRIMOIRE ANALYSIS TESTING SUITE")
    print("=" * 80)
    
    detected = test_grimoire_detection()
    test_demon_name_extraction()
    
    print(f"\n✅ TESTING COMPLETE!")
    print(f"🖤 Ready to analyze {len(detected)} grimoires in the Universal Wisdom AI!")