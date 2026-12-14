"""Candidate tournament for a <=1000 character character-lock formula.

Each candidate is scored on the published judging axes: character
consistency, sound and lip-sync, visual quality, reusability and clarity.
A candidate over the character cap is disqualified outright.
"""

CAP = 1000

CANDIDATES = {
    "dense-checklist": (
        "LOCK THE LOOK+VOICE - original hero Nia,9: round face, copper bob, teal clip, "
        "freckles, mustard raincoat, red boots, 3-head proportions, palette #E8A33D/#146B6B/#C33B2E.\n"
        "1 CANON SHEET: front/side/back, 6 expressions, 4 poses, outfit/prop close-ups, flat light. "
        "Approve one hero frame; freeze an identity block (face/hair/outfit/palette/proportions) and paste it verbatim in every prompt.\n"
        "2 SHOT TEMPLATE: [identity block]+[action/pose]+[camera lens/angle/move]+[set+lighting]+"
        "[style: flat 2D, bold outline]. Negative: new face/hair/outfit, extra fingers, morph, text, watermark.\n"
        "3 CONTINUITY: same seed family; hero reference image + IP-Adapter or character LoRA 0.7-0.9 on every shot; "
        "lock wardrobe/props/background palette; seed each shot from the prior last frame; cut on action, keep eyeline/screen direction.\n"
        "4 VOICE: one cloned/recorded profile (age/pitch/pace/accent), same TTS voice+seed, -16 LUFS. "
        "Audio first: <=2.5 words/sec, marked pauses; lip-sync to the waveform, mouth shapes on stressed vowels. "
        "Ambience -28dB, music ducked 12dB under speech, SFX only on visible hits.\n"
        "5 FINISH: drift/flicker fix order re-roll seed > inpaint face/hands > deflicker; interpolate 12->24fps; "
        "upscale 2x after cleanup; export 1080x1920 H.264 CRF16, AAC 192k.\n"
        "FIX: face drifts=raise ref weight, lower motion; outfit swaps=repeat outfit anchors+negative; "
        "lips off=shorten line, re-time; flicker=lock seed+deflicker."
    ),
    "workflow-first": (
        "Make one character sheet before any scene: front, side, back, expressions and poses, with face, hair, "
        "outfit, colours and proportions written as a fixed identity sentence. Reuse that sentence, the same seed, "
        "a reference image and a character LoRA in every shot prompt, changing only action, camera, set and lighting. "
        "Add a negative prompt against redesigns, extra fingers and text. Keep wardrobe, props and backgrounds locked, "
        "start shots from the previous last frame and cut on movement. Record or clone one voice, keep its pitch, pace "
        "and accent, write short lines, generate dialogue before animation and lip-sync to it. Layer quiet ambience, "
        "ducked music and action-matched sound effects. Clean flicker and drift, interpolate, upscale and export at "
        "1080x1920. If the face changes, raise reference weight; if lips slip, shorten and re-time the line."
    ),
    "template-heavy": (
        "IDENTITY (never edit): original Milo, 8, oval face, black fringe, gap tooth, green hoodie, striped socks, "
        "4-head proportions, palette #2E7D5B/#F2C14E/#333333.\n"
        "REF: sheet with front/side/back, 6 expressions, 4 poses, prop close-ups; one approved hero frame is canon.\n"
        "PROMPT=[identity verbatim][action][camera: 35mm, angle, move][set+light][flat 2D, bold outline] "
        "NEGATIVE=new face/hair/outfit, morph, extra fingers, text.\n"
        "LOCK: same seed family, reference image/IP-Adapter or LoRA 0.8 every shot, fixed wardrobe/props/background, "
        "prior last frame starts the next shot, cut on action, matched eyelines.\n"
        "SOUND: one voice profile and TTS seed, -16 LUFS, audio first, short lines with marked pauses, lip-sync to waveform; "
        "ambience low, music ducked under speech, SFX on visible contact.\n"
        "FINISH: re-roll/inpaint/deflicker for drift and flicker, 12->24fps interpolation, 2x upscale, 1080x1920 CRF16 export.\n"
        "FIX face=more ref weight; outfit=repeat anchors; lips=re-time; flicker=lock seed."
    ),
    "sound-forward": (
        "Cast the voice and face together: original Sana, 10, heart face, indigo braids, silver earring, coral jacket, "
        "white sneakers, palette #3B4CC0/#FF7A59/#F5EFE0. Build a reference sheet (front/side/back, expressions, poses, "
        "outfit and prop details) and freeze one identity block for face, hair, outfit, palette and proportions. "
        "Every shot prompt is identity block + action + camera + set/lighting + style, with a negative prompt banning "
        "redesign, morphing, extra fingers and text. Hold continuity with one seed family, the hero reference image, "
        "IP-Adapter or a character LoRA at 0.7-0.9, locked wardrobe/props/backgrounds and last-frame handoffs between shots. "
        "Use a single cloned voice profile, same TTS seed and loudness, record dialogue first at a measured pace, then "
        "lip-sync mouth shapes to stressed sounds. Keep ambience quiet, duck music under lines and place SFX on visible hits. "
        "Repair drift by re-rolling or inpainting, deflicker, interpolate to 24fps, upscale 2x and export 1080x1920. "
        "Troubleshoot: drifting face, raise reference weight; slipping lips, shorten the line."
    ),
}

CANDIDATES["final-merged"] = (
    "LOCK LOOK+VOICE:Nia,9(original)-round face,copper bob,teal clip,freckles,mustard raincoat,red boots,3-head build.\n"
    "1 CANON sheet front/side/back,6 expr,4 poses,outfit/prop close-ups;approve 1 hero frame."
    "Freeze identity(face/hair/outfit/palette/proportions),paste verbatim every prompt.\n"
    "2 TEMPLATE [identity]+[action]+[camera lens/angle/move]+[set+lighting]+[flat 2D,bold outline]."
    "Negative:new face/hair/outfit,morph,extra fingers,text.\n"
    "3 LOCK one seed family;hero ref+IP-Adapter/LoRA 0.7-0.9/shot;lock wardrobe/props/bg;"
    "open on prior last frame;cut on action,match eyeline.\n"
    "4 VOICE one cloned profile(age/pitch/pace/accent),same TTS+seed,-16LUFS.Audio first,<=2.5 words/s,marked pauses;"
    "lip-sync waveform,mouth on stressed vowels.Ambience-28dB,music ducked12dB under speech,SFX on hits.\n"
    "5 FINISH drift/flicker:re-roll>inpaint face/hands>deflicker;interp12->24fps;upscale2x;export1080x1920 H.264 CRF16 AAC192k.\n"
    "FIX face=raise ref/lower motion;outfit=repeat anchors+negative;lips=shorten/re-time."
)

AXES = {
    "consistency": ["sheet", "identity", "face", "hair", "outfit", "palette", "proportions",
                    "seed", "ref", "lora", "wardrobe", "props", "bg", "last frame"],
    "sound": ["voice", "tts", "lufs", "lip-sync", "waveform", "ambience", "music", "sfx", "pauses"],
    "finish": ["flicker", "drift", "inpaint", "deflicker", "interp", "upscale", "export", "1080x1920"],
    "reuse": ["template", "prompt", "negative", "camera", "lighting", "style", "fix", "verbatim"],
}


def score(text):
    low = text.lower()
    axes = {name: sum(term in low for term in terms) for name, terms in AXES.items()}
    numbered = sum(f"{n} " in text or f"{n}:" in text for n in range(1, 7))
    defaults = sum(ch.isdigit() for ch in text) / 10.0
    total = sum(axes.values()) * 10 + numbered * 3 + defaults
    if len(text) > CAP:
        total = -1
    return total, axes


if __name__ == "__main__":
    rows = []
    for name, text in CANDIDATES.items():
        total, axes = score(text)
        rows.append((total, name, len(text), axes))
    for total, name, size, axes in sorted(rows, reverse=True):
        print(f"{name:18s} chars={size:4d} score={total:6.1f} axes={axes}")
    winner = max(CANDIDATES.items(), key=lambda item: score(item[1])[0])
    print("WINNER", winner[0], len(winner[1]))
