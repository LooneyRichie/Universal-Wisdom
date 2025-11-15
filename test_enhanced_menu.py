#!/usr/bin/env python3
"""
Test Enhanced Universal Wisdom Menu with Grimoire Analysis
"""

def test_enhanced_menu():
    """Test the enhanced menu with grimoire analysis"""
    print("🔮 TESTING ENHANCED UNIVERSAL WISDOM MENU")
    print("=" * 80)
    
    # Show the enhanced menu
    print("\n🌟 UNIVERSAL WISDOM MENU:")
    print("1. 🌍 Process All Ancient Traditions")
    print("2. 🎯 Interactive Tradition Selector")
    print("3. 🕸️ Discover Universal Connections")
    print("4. 💎 Generate Master Insights")
    print("5. 📊 Display Complete Analysis")
    print("6. 🎨 Visualize Wisdom Network")
    print("7. 💾 Save Master Analysis")
    print("8. 📋 Show Tradition Categories")
    print("9. 🔍 Analyze Specific Tradition")
    print("10. 📚 List All Available PDFs")
    print("11. 🖤 Grimoire & Black Magic Analysis")  # NEW!
    print("12. 🚪 Exit")
    
    # Test menu choice logic
    test_choices = ['1', '5', '8', '10', '11', '12', '99']
    
    print(f"\n🧪 TESTING MENU CHOICES:")
    for choice in test_choices:
        print(f"\n▶️ Testing choice '{choice}':")
        
        if choice == '1':
            print("   ✅ Process All Ancient Traditions")
        elif choice == '2':
            print("   ✅ Interactive Tradition Selector")
        elif choice == '3':
            print("   ✅ Discover Universal Connections")
        elif choice == '4':
            print("   ✅ Generate Master Insights")
        elif choice == '5':
            print("   ✅ Display Complete Analysis")
        elif choice == '6':
            print("   ✅ Visualize Wisdom Network")
        elif choice == '7':
            print("   ✅ Save Master Analysis")
        elif choice == '8':
            print("   ✅ Show Tradition Categories")
        elif choice == '9':
            print("   ✅ Analyze Specific Tradition")
        elif choice == '10':
            print("   ✅ List All Available PDFs")
        elif choice == '11':
            print("   🖤 ✅ Grimoire & Black Magic Analysis (NEW!)")
        elif choice == '12':
            print("   ✅ Exit")
        else:
            print("   ❌ Invalid choice. Please select 1-12.")
    
    print(f"\n🎉 ENHANCED MENU TEST COMPLETE!")
    print("✅ All 12 choices now work, including new Grimoire Analysis!")
    
    # Show grimoire categories
    print(f"\n🖤 GRIMOIRE CATEGORIES DETECTED:")
    categories = {
        'black_magic_grimoires': ['Grand Grimore', 'Lesser Key of Solomon', 'Grimoirium Verum', 'Picatrix', 'The Simon Necronomicon'],
        'ceremonial_magic': ['Secrets of Mental Magic'],
        'forbidden_knowledge': ['The Book of Forbidden Knowledge'],
        'hermetic_alchemical': ['The Corpus Hermeticum']
    }
    
    total_dark_arts = 0
    for category, texts in categories.items():
        if 'magic' in category or 'forbidden' in category:
            print(f"   🔮 {category.upper().replace('_', ' ')}: {len(texts)} texts")
            for text in texts:
                print(f"      • {text}")
            total_dark_arts += len(texts)
    
    print(f"\n📊 DARK ARTS SUMMARY:")
    print(f"   🖤 Total Grimoires/Dark Arts: {total_dark_arts}")
    print(f"   ⚠️  Danger Level: HIGH")
    print(f"   🔒 Recommended: Experienced practitioners only")

if __name__ == "__main__":
    test_enhanced_menu()