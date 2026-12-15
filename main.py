"""Write the reusable same-face AI image formula to /output/entry.txt."""
import os

ENTRY = 'SAME-FACE FORMULA—paste LOCKS verbatim;change only [slots].\nFACE Mira Vale,34:long-oval,soft-square jaw,high cheekbones;almond hazel eyes 1 eye-width apart,heavy lids,straight brows;straight narrow nose,full lower lip,chin cleft;warm-olive porous skin,mole left of mouth,scar right brow;black chin bob,centre part,widow\'s peak,silver streak left temple.\nSTYLE+LIGHT:photoreal editorial 85mm f/2.8;palette ivory#E8DCC8/olive#5A6148/rust#A44A2A;3200K key 45° left,soft shadow,teal rim right,low contrast,fine grain.\nTEMPLATE:"[FACE]+[STYLE+LIGHT],[pose=¾,gaze lens],[wardrobe=rust coat],[camera=waist-up eye-level],[scene=ivory studio],same woman,same face/hair/skin"\nSCENES(locks fixed):1 defaults/studio 2 walking,olive raincoat,wet Kyoto alley 3 seated reading,ivory knit,close-up,rainy train window.\nREUSE:swap FACE only,any character.\nCHECK FAIL:mole/scar/streak gone/mirrored;eye/jaw drift;hands≠5 fingers;key not left/rim absent;new hues;plastic skin. PASS:all locks clear at thumbnail.'


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
