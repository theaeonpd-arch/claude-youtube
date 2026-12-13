"""Build shotlist.json for the "Come into Light" MV (v2: live-action cinematic).

Usage:
    python3 build_shotlist.py            # writes shotlist.json next to this file

v2 rules (see treatment.md, "Görsel dil v2 ve maske motifi"):
- Claura's identity: Element "Claura Ardolf (gerçek)" + clean face reference, in every
  shot she appears in. Each shot also gets the approved hero frame of its act and
  moodboard images as style references, so face, costume and grade stay consistent.
- 2.39:1 (21:9), photoreal, 35mm film grain. No lip-sync.
- Costume: one flowing, layered tulle-and-chiffon dress whose blue fades act by act
  (powder blue -> white); it billows in wide arcs when she moves.
- Act 1: the community must look genuinely warm and trustworthy; nothing eerie yet. They wear
  varied, airy chiffon dresses in soft shades; from act 2 they turn into identical plain white
  linen (the uniform shows as the warmth wears off), and masks come in act 3.
- Flowers grow in her hair by themselves: bud -> a few -> many -> a living crown.
- Masks (woven linen, braided straw crown, mouthless, shaped like Claura's face):
  hidden in act 1, carried in act 2, put on in the bridge, worn by all in act 4,
  Claura wears one in the final shot.
"""
import json
import os

EL = "10a096d9-d21f-4502-be7e-36c68ace4297"          # Element: Claura Ardolf (gerçek)
FACE = "0e402755-8eb5-4a72-811e-5fc4d2a01a63"        # approved no-freckle portrait
MASK = "a05af439-13b5-4b85-b560-d7bccba94021"        # approved mask design
MB = {  # moodboard uploads (Higgsfield media IDs)
    1: "ca31df6b-484e-41b6-9118-b577dd30e611", 2: "1c91a214-3b3f-4491-b81f-7d1bb5cb684a",
    3: "12ad45f2-0c23-4ade-9c4a-f570a17b4799", 5: "b9ee3574-1fa1-472e-800a-b3dfb7c9c2a1",
    6: "c96a6b20-bc7c-4db6-813f-a6399f0266ad", 8: "30dca36d-5238-429f-ac2b-541cb1b35c89",
    9: "2a76b36f-35c2-4f26-add3-dcc64f8d34b3", 10: "4a7307d9-48b5-4725-b95c-6094a70382fd",
    11: "4adfc812-d087-4593-937f-a5937e23b387", 12: "4b88ef83-4a0f-42b7-a7fa-92aca9beb8f7",
    13: "14a4e01e-5894-48cd-a994-f7aeaeede5c4",
}
# Approved hero frames per act (job IDs). Act 3/4 share the masked-night look.
HERO = {
    1: "00ac2c99-0bed-44df-a990-9dbf117dbb55",  # v3 (user pick A): vivid, tulle dress, warm community
    2: "73d27e59-1648-4b12-8cd3-96c23c726d53",  # birch-clearing dance
    3: "b6c4ce44-f541-4375-99d4-df0d44993c12",  # silence, masks to camera (tulle edit of 172a1eb8)
    4: "1299f174-43cf-4868-9a93-55251c47a72d",  # fire, masked dancers (tulle edit of 3fd57330)
    5: "0a93d1b8-f3fd-4d62-806e-dcebc3e613c8",  # final eyes through mask
}
STYLE_REFS = {1: [12, 11, 8], 2: [3, 10, 2], 3: [9, 11, 12], 4: [6, 3, 5], 5: [8]}

GRADE = {
    1: "radiant, richly saturated midsummer daylight under a sun that never sets, as vivid as "
       "the moodboard: deep cerulean sky with soft white clouds, strong warm sunlight on skin, "
       "lush emerald meadow, abundant flowers in full colour (blush and peach roses, poppy red, "
       "sunflower yellow, white daisies, lilac), linen whites glowing; sweet, lovely, almost too "
       "perfect; never washed out, never grey, never faded",
    2: "warm honey-gold afternoon, low sun through birch trees, long shadows, flare streaks",
    3: "endless golden evening turning into a cold blue white night that never fully darkens, "
       "amber and pale blue",
    4: "night lit only by a towering bonfire, hard orange firelight, crushed blacks, flying "
       "embers and ash, heavy halation around flames",
    5: "cold grey-white dawn after the fire, desaturated pastel, last embers, smoke",
}
DRESS = {
    1: "a flowing powder-blue dress of layered sheer tulle and chiffon (as in the approved model sheet): "
       "a fitted bodice with a softly pointed waist seam and a gently rounded neckline, sheer puffed chiffon "
       "sleeves gathered at narrow wrist cuffs, and a full layered skirt that ends at the ankles, bare feet "
       "visible, never sweeping the ground; the skirt billows in wide arcs as she moves; the only blue in the frame",
    2: "the same flowing tulle-and-chiffon dress, its blue noticeably paler and washed out",
    3: "the same flowing tulle-and-chiffon dress, now an almost-white very faint blue",
    4: "the same flowing tulle-and-chiffon dress, nearly white, torn and sooty at the hem",
    5: "the same flowing tulle-and-chiffon dress, fully white",
}
FLOWERS = {
    1: "long loose wavy jet-black hair",
    2: "long loose wavy jet-black hair with a few small white wildflowers growing in it by themselves",
    3: "long loose wavy jet-black hair with many small white wildflowers sprouting from it by themselves",
    4: "long loose wavy jet-black hair overflowing with small white wildflowers that have grown on their own",
    5: "long loose wavy jet-black hair",
}
# The community: big flower crowns from the very first shot (user note, 2026-12-06).
# Never blue on anyone but Claura.
COMMUNITY = {
    1: "The other women wear airy, flowing dresses of chiffon and cotton voile in varied soft shades "
       "(ivory, cream, blush, butter, peach) and different cuts, with colourful floral embroidery and "
       "ribbons, and huge, lush, overflowing flower crowns of roses, daisies, poppies, sunflowers and "
       "wild grasses in full saturated colour; nobody else wears any blue. They look genuinely warm, "
       "kind and trustworthy: varied ages, hairstyles and natural relaxed expressions, real laughter; "
       "nothing uniform, staged, eerie or cult-like.",
    2: "The other women now wear plainer off-white linen dresses and huge, lush flower crowns of roses, daisies, poppies "
       "and sunflowers glowing in the golden light; nobody else wears any blue.",
    3: "The other women wear identical plain white linen dresses and flower crowns.",
}
# The feast table (user note, 2026-12-06): one enormous long banquet table, same in every table scene.
TABLE = ("one enormous long banquet table under the open sky with a white tablecloth and wooden chairs "
         "along it, laden with every kind of food: braided breads, berry pies, flower-topped cakes, bowls of "
         "wild strawberries and cherries, platters of fruit, cheeses, new potatoes with dill, jugs of milk and "
         "elderflower lemonade, wildflower garlands running down its length")
# Claura is strikingly beautiful; the frame should make the viewer feel it (user note, 2026-12-06).
CLAURA = ("<<<EL>>> (the woman from the face reference: same exact face, clear porcelain skin "
          "with no freckles, sky-blue eyes with a dark limbal ring; breathtakingly beautiful, a luminous, "
          "captivating beauty that draws every eye, lit flatteringly)")
MASK_TXT = ("identical handmade masks of smooth woven linen with a braided straw crown, mouthless, "
            "two almond eye holes, crudely shaped like a young woman's face (as in the mask reference)")
BASE = ("Photoreal live-action cinematic film still, anamorphic 2.39:1, 35mm Kodak film grain, "
        "folk-horror pastoral music video. ")
TAIL = " Other women have their own different faces. No text. Real photograph, not illustration."

# id, act, section, approx_start, dur, shot, claura_in_shot, mask_ref, action
S = [
(1,1,"intro","0:00",6,"macro",0,0,"dew-covered meadow grass at dawn; the hem of a flowing powder-blue tulle skirt and one bare foot brush through frame; no other people"),
(2,1,"intro","0:06",6,"extreme wide",0,0,"a loose, happy group of women in flowing dresses and big flower crowns strolls and chats along a sunlit ridge through a meadow of pink, yellow and lilac wildflowers, some arm in arm, one twirling, tiny against a deep blue summer sky"),
(3,1,"intro","0:12",5,"wide symmetrical",1,0,"CLAURA stands small in the lower third of a vast meadow of pastel wildflowers with white butterflies, arms close to her body, watching the far procession with a distant, guarded gaze; she wears DRESS; FLOWERS"),
(4,1,"intro","0:18",5,"close-up",1,0,"CLAURA's face in soft haze, composed and cool, eyes alert, lips relaxed; FLOWERS"),
("T1",1,"title card","0:23",2,"black",0,0,"sudden cut to black; widely spaced letters C L A U R A appear in a thin serif; hard cut back"),
(5,1,"verse 1 - tables dressed in white","0:25",7,"wide",1,1,"CLAURA walks a grass path toward old wooden farmhouses painted in faded pastel colours with flower boxes, where women lay a very long table in white cloth with wild strawberries, small flower-topped cakes, ribbons and jars of pastel flowers; easy to miss, a small mask hangs in shadow among drying flowers and tools on the farthest wall; she wears DRESS"),
(6,1,"verse 1 - little flowers by my side","0:32",5,"insert",0,0,"at the feast table (TABLE), hands place tiny colourful flowers beside the one empty place setting in front of an empty wooden chair, among wild strawberries, pies and a small flower-topped cake"),
(7,1,"verse 1 - touched my shaking hand","0:37",5,"extreme close-up",0,0,"a trembling hand with a sheer powder-blue chiffon sleeve rests on the white tablecloth; another woman's hand gently covers it"),
(8,1,"verse 1 - like she had always known me","0:42",6,"medium two-shot",1,0,"CLAURA sits on a wooden chair at the feast table (TABLE); beside her a young woman in a flower crown smiles warmly at her as if she has always known her, holding her hand; CLAURA is hesitant; around them women eat, pour lemonade and laugh; she wears DRESS"),
(9,1,"verse 1 - carried winter long enough","0:48",6,"close-up",1,0,"CLAURA's guarded face softens for the first time: the corners of her lips lift slightly, her eyes glisten; FLOWERS"),
(10,1,"verse 1 - the whole room cried with me","0:54",7,"wide symmetrical",1,0,"the feast in full swing at the feast table (TABLE), everyone seated on chairs along it, eating, passing dishes and laughing; CLAURA sits on a chair behind the table at its center; her eyes fill for the first time, and in that same instant the whole table falls still mid-laugh, every woman's face softening into exactly her expression, each laying a hand over her own heart at the same moment, as if they feel what she feels (lyric metaphor: no literal mass weeping); it reads as tenderness, only on a second viewing as uncanny; she wears DRESS"),
(11,1,"pre - breathe in / breathe out","1:01",5,"medium",0,0,"women lying and sitting in the sunny grass in loose, natural groups, heads on each other's shoulders, eyes closed in the sun, smiling, breathing slowly; only subtly, their breaths rise and fall together"),
(12,1,"pre - breathe in / breathe out","1:06",5,"close-up",1,0,"CLAURA closes her eyes and breathes, discovering her breath has fallen into the same rhythm as everyone around her; FLOWERS"),
(13,1,"pre - give us what is left of you","1:11",4,"macro insert",1,0,"a single tiny white flower bud slowly opening by itself in CLAURA's long jet-black hair; nobody placed it"),
(14,1,"chorus 1","1:15",7,"wide low angle",1,0,"laughing women in flowing dresses hold hands and turn in a joyful circle dance in the pastel meadow; they draw CLAURA in; she dances off-rhythm, her own way, apart from their steps; she wears DRESS"),
(15,1,"chorus 1","1:22",5,"medium",1,0,"CLAURA laughs for the first time, head tilted, spinning hand in hand with the women, still a little out of step; FLOWERS"),
(16,1,"chorus 1 - close your eyes","1:27",6,"close-up",1,0,"unseen hands tie a sheer white lace veil over CLAURA's eyes like a blindfold, a band of vivid multicoloured embroidered flowers covering her eyes; her lips part softly"),
(17,1,"chorus 1","1:33",7,"overhead",0,0,"top-down view of dancers in white holding hands in rings around one woman in powder blue at the center, their bodies forming the petals of a flower on the grass"),
(18,1,"choir - close your eyes","1:40",8,"medium slow motion",1,0,"CLAURA dances with the floral lace veil over her eyes, the others move in sync around her, pastel blur; she wears DRESS"),
(19,2,"verse 2 - flowers in my hair","1:48",6,"close-up",1,0,"women gently comb CLAURA's hair and find small white flowers already growing in it; they smile as if this is normal; FLOWERS; she wears DRESS"),
(20,2,"verse 2 - honey in the air","1:54",5,"insert",0,0,"(lyric metaphor, show no real honey or bees) thick golden sunbeams pour through birch leaves, pollen and dust hang motionless in them like suspended syrup, the air looks warm, sweet and strangely sticky; a woman's fingertips drift through a beam and the light seems to cling to them"),
(21,2,"verse 2 - everybody knew the steps","2:00",6,"wide",1,1,"a folk circle dance in a birch clearing where everyone moves in perfect step; CLAURA is half a beat behind, watching their feet; at the edge of the ring two women hold masks loosely at their sides, unremarked; she wears DRESS"),
(22,2,"verse 2 - left foot, right foot","2:06",5,"low extreme close-up",0,0,"many bare feet stepping in perfect sync on grass, one pair a fraction late and catching up"),
(23,2,"verse 2 - someone falls","2:11",6,"medium",0,0,"a dancer in white falls hard to the ground; the circle keeps moving around her without stopping, faces calm and silent"),
(24,2,"verse 2 - we make no sound","2:17",5,"close-up",1,0,"CLAURA flinches as if she felt the fall in her own body: eyes widen, lips part, a hand to her ribs; FLOWERS"),
(25,2,"verse 2 - until the screaming sounds like song","2:22",6,"wide",1,0,"the whole circle opens their mouths in one collective scream that looks like singing; CLAURA joins a moment late; she wears DRESS"),
(26,2,"breathe - if you burn","2:28",6,"medium tracking",0,1,"in the birch clearing, the same women as in the act 2 circle dance (cream and white linen blouses and dresses with floral embroidery and ruffled hems, huge flower crowns; blonde, light-brown and auburn hair, none black) pass a flame from torch to torch down their line; a mask hangs from one woman's belt"),
(27,2,"breathe - we burn too","2:34",6,"close-up",1,0,"CLAURA breathing with eyes closed in perfect rhythm with the others; FLOWERS"),
(28,2,"chorus 2","2:40",8,"wide",1,0,"a large circle dance in the birch clearing, every dancer breathes and steps as one; CLAURA is almost in step now, smiling; she wears DRESS; FLOWERS"),
(29,3,"you are home","2:52",6,"overhead",1,0,"concentric rings of dancers in white slowly tighten around CLAURA standing in the center"),
(30,3,"don't look back","2:58",5,"medium from behind",1,0,"CLAURA half turns to look back toward the empty edge of the meadow; a gentle hand turns her face back to the circle; FLOWERS"),
(31,3,"bridge - someone holding me","3:12",7,"close-up",1,0,"many hands hold CLAURA's arms, shoulders and hair, tender at first, then too many hands; FLOWERS"),
(32,3,"bridge - how tightly","3:21",5,"extreme close-up insert",0,0,"fingers pressing firmly into a faint-blue sheer chiffon sleeve, the fabric creasing under the grip"),
(33,3,"bridge - they closed the circle around me","3:27",7,"wide static",1,1,"one by one the dancers lift their masks and put them on, closing in until CLAURA disappears behind a wall of white backs and masked faces; she wears DRESS"),
(34,3,"long silence","3:36",6,"wide symmetrical",1,1,"total stillness: dozens of masked figures in a ring all turn their heads to stare straight into the camera at the same instant; CLAURA stands in the center with her back to us, the only one looking at them; smoke and embers hang motionless"),
(35,3,"and I smiled.","3:40",4,"close-up",1,0,"CLAURA smiles fully: lip corners rise, cheeks lift, eyes narrow softly; warm and deeply unsettling; FLOWERS"),
(36,4,"COME INTO THE LIGHT","3:42",5,"extreme wide",0,1,"a huge bonfire erupts in the clearing, sparks rising into the sky, silhouettes of masked dancers around it"),
(37,4,"let the old world burn away","3:47",6,"medium handheld",1,1,"frenzied ecstatic dance around the fire, every dancer masked, hair flying, white dresses lit orange; CLAURA among them, unmasked, dancing in perfect unison with them for the first time; she wears DRESS"),
(38,4,"you were never meant to stay","3:53",5,"close-up",1,1,"CLAURA dancing, firelight on her face, eyes half closed, the flowers in her hair beginning to tangle together by themselves into a living crown; masked faces blur behind her; FLOWERS"),
(39,4,"every voice becomes your voice","3:58",6,"extreme close-up montage",0,1,"rapid details of identical mouthless masks in firelight, eye holes catching the flames"),
(40,4,"breathe when we breathe","4:04",6,"overhead",0,1,"masked dancers spiral around the bonfire like a vortex of white and orange"),
(41,4,"cry when we cry","4:10",5,"medium close-up",1,1,"HERO: CLAURA stands still inside the spinning masked crowd, the only unmasked face, tears running, eyes wide with terror and pull at once; FLOWERS; she wears DRESS"),
(42,4,"dance when we dance","4:15",6,"low angle",0,0,"bare feet stamping the ground around the fire, embers and trampled flowers"),
(43,4,"smile when we smile","4:21",6,"wide",1,1,"every masked dancer turns toward the camera at once; mouthless masks; in the middle CLAURA is the only one who can smile, and she does, tears still on her face"),
(44,4,"chant (one continuous take)","4:27",15,"handheld 360 orbit",1,1,"one continuous handheld take circling CLAURA as masks, fire, sparks and petals swirl around her; the flowers in her hair have grown into a full uneven living crown, stems and fine roots threading through her hair, placed by no one; FLOWERS; she wears DRESS"),
(46,4,"chant peak","4:42",6,"wide",0,1,"the fire roars and the masked dance reaches its peak, then everything freezes"),
(47,5,"who was I before the flowers?","4:48",6,"close-up",1,0,"everything has stopped; CLAURA alone at dawn, smoke drifting, the crown of flowers wilting, a small woven mask in her hands; she looks down at it; she wears DRESS"),
(48,5,"nothing hurts here","4:54",8,"slow push-in",1,1,"slow push-in as CLAURA lifts the mask and puts it on herself; her real eyes appear in the eye holes"),
(49,5,"nothing hurts","5:02",7,"extreme macro",1,1,"HERO: extreme close-up through the mask's eye holes: CLAURA's sky-blue eyes, upper lids heavy and half lowered, lower lids red-rimmed and brimming, an unfocused gaze into the lens, a tear running from the inner corner; deep disappointment turning into surrender; one tiny white flower grows from the straw at the temple"),
(50,5,"nothing.","5:09",3,"black",0,0,"cut to black"),
("E1",5,"logo outro","5:12",6,"black",0,0,"from black, a last ember glow draws the AETHANA logo; the long tail of the h is drawn last"),
("E2",5,"logo outro","5:18",3,"black",0,0,"under the logo: ( CLAURA ) and I / VI"),
]


def build():
    out = []
    for sid, act, sec, t, d, shot, cl, mk, txt in S:
        hero = txt.startswith("HERO: ")
        a = txt.replace("HERO: ", "")
        a = a.replace("(TABLE)", "(" + TABLE + ")")
        a = a.replace("DRESS", DRESS[act]).replace("FLOWERS", FLOWERS[act])
        if cl:
            a = a.replace("CLAURA's", CLAURA + "'s", 1).replace("CLAURA", CLAURA, 1)
            a = a.replace("CLAURA's", "her").replace("CLAURA", "she")
        a = a.replace("<<<EL>>>", f"<<<{EL}>>>")
        masks = (" The community wears " + MASK_TXT + "." if mk and act >= 3 else
                 " Masks shown are " + MASK_TXT + "." if mk else "")
        is_black = shot == "black"
        refs = []
        if cl:
            refs.append({"value": FACE, "role": "image_references", "why": "face"})
        if mk:
            refs.append({"value": MASK, "role": "image_references", "why": "mask design"})
        if not is_black and HERO[act]:
            refs.append({"value": HERO[act], "role": "image_references", "why": f"act {act} hero frame (look, costume, grade)"})
        if cl and act == 2:  # act 2 hero still shows the old linen dress
            refs.append({"value": HERO[1], "role": "image_references", "why": "tulle dress (act 1 hero)"})
        if not is_black:
            refs += [{"value": MB[m], "role": "image_references", "why": f"moodboard {m:02d}"} for m in STYLE_REFS[act][:2]]
            if "veil" in txt and act == 1:  # floral blindfold veil (moodboard 08)
                refs.append({"value": MB[8], "role": "image_references", "why": "moodboard 08 (veil)"})
        crowd = "" if (mk and act >= 3) or act not in COMMUNITY else " " + COMMUNITY[act]
        img = "" if is_black else (BASE + f"{shot} shot. " + a + "." + masks + crowd +
                                   f" Light and grade: {GRADE[act]}." +
                                   " Use the non-face references only for mood, light, costume and texture." + TAIL)
        vid = "" if is_black else (f"{shot}. {a}.{masks} Natural, deliberate camera movement, "
                                   f"{GRADE[act]}. Keep her face identical to the start frame. No lip-sync.")
        close = shot.startswith(("close", "extreme", "medium close", "slow push", "medium two"))
        out.append({
            "id": sid, "act": act, "section": sec, "approx_start": t, "duration_s": d,
            "shot": shot, "claura_in_shot": bool(cl), "element_id": EL if cl else None,
            "mask": bool(mk), "hero_shot": hero,
            "image_model": "-" if is_black else "nano_banana_pro (21:9) -> keyframe, approve before video",
            "video_model": "-" if is_black else ("seedance_2_0 (start_image = approved keyframe, element)"
                                                 if (cl and close) else "kling3_0 (start_image = approved keyframe)"),
            "references": refs,
            "action": txt.replace("HERO: ", ""),
            "image_prompt": img, "video_prompt": vid,
        })
    return out


if __name__ == "__main__":
    data = build()
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shotlist.json")
    json.dump(data, open(path, "w"), ensure_ascii=False, indent=1)
    gen = [x for x in data if x["image_prompt"]]
    print(len(data), "entries;", len(gen), "keyframes;", sum(x["duration_s"] for x in data), "s")
