import json,sys
SOUL="c115df51-3964-4218-b1f6-c8cca274d06c"; EL="5f95a426-c404-4739-89e7-a0c86a4b588b"
STY={1:"hazy pastel dawn meadow, soft mist, overexposed whites, pale pink and pastel blue tones",
     2:"warm honey-gold afternoon light, low sun, gentle haze",
     3:"golden low sun that never sets, long shadows, warm amber light",
     4:"midnight twilight with a deep blue sky that never fully darkens, huge bonfire, orange and ember-red light, flying sparks, motion blur",
     5:"intimate darkness, last orange glow of fire, extreme shallow depth of field"}
BASE="Cinematic 35mm film still, folk-horror pastoral music video, soft halation, natural film grain, "
C_ARR="Claura wears a long black long-sleeve dress with a sheer pastel-blue organza drape"
C_WHITE="Claura wears a hand-embroidered off-white linen dress"
shots=[
# id, act, section, approx_start, dur, shot, ref, action
(1,1,"intro","0:00",6,"macro","none","dew-covered meadow grass, the hem of a white linen dress brushes through frame, choir off-screen"),
(2,1,"intro","0:06",6,"wide","none","a long line of women in white linen dresses and flower crowns walks away through a misty pastel meadow toward a soft hill, seen from behind"),
(3,1,"intro","0:12",5,"medium","soul","CLAURA stands alone at the edge of the meadow, arms held close to her body, watching the procession with a calm, distant gaze; "+C_ARR),
(4,1,"intro","0:18",5,"close-up","soul","CLAURA's face in the mist, composed and cool, eyes attentive, lips relaxed"),
(5,1,"verse 1 - tables dressed in white","0:24",7,"wide symmetrical","none","a very long table dressed in white cloth in the middle of the meadow, women in white laying small wild flowers along it"),
(6,1,"verse 1 - little flowers by my side","0:31",5,"insert","none","hands placing tiny white flowers beside an empty place setting on white linen"),
(7,1,"verse 1 - touched my shaking hand","0:36",5,"extreme close-up","none","a trembling woman's hand resting on white tablecloth, another woman's hand gently covers it"),
(8,1,"verse 1 - like she had always known me","0:41",6,"medium two-shot","element","a young woman with a lush flower crown smiles warmly at <<<EL>>> as if she has always known her, holding her hand at the table"),
(9,1,"verse 1 - carried winter long enough","0:47",6,"close-up","soul","CLAURA's face begins to soften for the first time: the corners of her lips lift slightly, her eyes glisten"),
(10,1,"verse 1 - the whole room cried with me","0:53",7,"wide","element","<<<EL>>> sits at the center of the long table crying quietly, and every woman at the table cries silently with her in perfect unison"),
(11,1,"pre - breathe in / breathe out","1:00",6,"medium","none","rows of women in white with closed eyes breathe in unison, chests rising and falling together"),
(12,1,"pre - breathe in / breathe out","1:06",5,"close-up","soul","CLAURA closes her eyes and breathes, discovering that her breath falls into the same rhythm as everyone around her"),
(13,1,"pre - give us what is left of you","1:11",4,"macro insert","none","a tiny white flower bud slowly opening by itself in long wavy jet-black hair"),
(14,1,"chorus 1","1:15",7,"wide low angle","element","women in white hold hands and turn in a slow, gentle circle dance in the pastel meadow; they draw <<<EL>>> into the circle"),
(15,1,"chorus 1","1:22",5,"medium","element","<<<EL>>> laughs for the first time, head tilted to the side, spinning hand in hand with the women"),
(16,1,"chorus 1 - close your eyes","1:27",6,"close-up","soul","unseen hands lay a sheer lace veil embroidered with small flowers over CLAURA's eyes; her lips part softly"),
(17,1,"chorus 1","1:33",7,"overhead","none","top-down view of dancers in white holding hands in rings around a single woman in the center, their bodies forming the petals of a flower on the grass"),
(18,1,"choir - close your eyes","1:40",8,"medium slow motion","element","<<<EL>>> dances with a floral lace veil over her eyes, the others move in sync around her, pastel blur"),
(19,2,"verse 2 - flowers in my hair","1:48",6,"close-up","soul","women braid wild flowers into CLAURA's hair; a thin pastel-blue ribbon is still woven into her temple braid; "+C_WHITE),
(20,2,"verse 2 - honey in the air","1:54",5,"insert","none","golden honey dripping slowly from a honeycomb on a white table, bees, warm haze"),
(21,2,"verse 2 - everybody knew the steps","2:00",6,"wide","element","a folk circle dance where everyone moves in perfect step; <<<EL>>> is half a beat behind, watching their feet"),
(22,2,"verse 2 - left foot, right foot","2:06",5,"low extreme close-up","none","many bare feet stepping in perfect sync on grass, one pair a fraction late and catching up"),
(23,2,"verse 2 - someone falls","2:11",6,"medium","none","a dancer in white falls hard to the ground; the circle keeps moving around her without stopping, faces calm and silent"),
(24,2,"verse 2 - we make no sound","2:17",5,"close-up","soul","CLAURA is startled: her eyes widen, lips part, and she flinches as if she felt the fall in her own body"),
(25,2,"verse 2 - until the screaming sounds like song","2:22",6,"wide","element","the whole circle opens their mouths in one collective scream that looks like singing; <<<EL>>> joins a moment late"),
(26,2,"breathe - if you burn","2:28",6,"medium tracking","none","a line of women in white light torches one from another, the flame passing down the line"),
(27,2,"breathe - we burn too","2:34",6,"close-up","soul","CLAURA breathing with eyes closed in perfect rhythm, her flower crown visibly fuller than before; "+C_WHITE),
(28,2,"chorus 2","2:40",8,"wide","element","a large circle dance on bare grass around a low flat stone covered in petals; every dancer breathes and steps as one; <<<EL>>> is fully in step now, smiling"),
(29,3,"you are home","2:52",6,"overhead","element","concentric rings of dancers in white slowly tighten around <<<EL>>> standing in the center"),
(30,3,"don't look back","2:58",5,"medium from behind","element","<<<EL>>> half turns to look back toward the empty edge of the meadow; a gentle hand turns her face back to the circle"),
(31,3,"bridge - someone holding me","3:12",7,"close-up","element","many hands hold <<<EL>>>'s arms, shoulders and hair, tender at first, then too many hands"),
(32,3,"bridge - how tightly","3:21",5,"extreme close-up insert","none","fingers pressing firmly into a linen sleeve, the fabric creasing under the grip"),
(33,3,"bridge - they closed the circle around me","3:27",7,"wide static","element","dancers in white close in until <<<EL>>> disappears behind a wall of white backs and flower crowns"),
(34,3,"long silence","3:36",6,"close-up","soul","complete stillness; CLAURA's face, expressionless, holding the silence"),
(35,3,"and I smiled.","3:40",4,"close-up","soul","CLAURA smiles fully: lip corners rise, cheeks lift, eyes narrow softly; warm and unsettling at once"),
(36,4,"COME INTO THE LIGHT","3:42",5,"wide","none","a huge bonfire erupts in the meadow, sparks rising into the deep blue midnight-sun sky, silhouettes of dancers around it"),
(37,4,"let the old world burn away","3:47",6,"medium handheld","element","frenzied ecstatic dance around the fire, hair flying, flower crowns, white dresses lit orange; <<<EL>>> among them"),
(38,4,"you were never meant to stay","3:53",5,"close-up","soul","CLAURA dancing wildly, firelight on her face, flowers grown thick in her hair, eyes half closed in ecstasy; "+C_WHITE),
(39,4,"every voice becomes your voice","3:58",6,"extreme close-up montage","none","many mouths singing the same word in unison, faces lit by fire, all with the same expression"),
(40,4,"breathe when we breathe","4:04",6,"overhead","none","dancers spiral around the bonfire like a vortex of white and orange"),
(41,4,"cry when we cry","4:10",5,"close-up","soul","CLAURA laughing and crying at once, tears on her cheeks glowing orange in the firelight"),
(42,4,"dance when we dance","4:15",6,"low angle","none","bare feet stamping the ground around the fire, embers and trampled flowers"),
(43,4,"smile when we smile","4:21",6,"wide","element","every dancer turns toward the camera at the same instant with the same smile; <<<EL>>> among them"),
(44,4,"chant","4:27",8,"handheld montage","element","chaos: sparks, torn veils and loose petals catching firelight, <<<EL>>> spinning at the center, speed ramps"),
(45,4,"chant","4:35",7,"medium","element","<<<EL>>>'s spinning slows; her flower crown has grown over her brow; the older women's crowns cover their whole faces"),
(46,4,"chant peak","4:42",6,"wide","none","the fire roars and the dance reaches its peak, then everything freezes"),
(47,5,"who was I before the flowers?","4:48",6,"close-up","soul","everything has stopped; CLAURA alone in frame, petals drifting, the noise gone, a quiet questioning look"),
(48,5,"nothing hurts here","4:54",8,"slow push-in","soul","slow push-in from CLAURA's face to her eyes; the fire reflects in her sky-blue irises"),
(49,5,"nothing hurts","5:02",7,"extreme macro","soul","extreme macro of CLAURA's eye: sky-blue iris with a thin near-black limbal ring and lighter radial texture; the fire reflection slowly fades, the gaze steadies into calm surrender and turns to look straight into the lens"),
(50,5,"nothing.","5:09",3,"black","none","cut to black"),
]
out=[]
for i,act,sec,t,d,shot,ref,act_txt in shots:
    a=act_txt.replace("<<<EL>>>",f"<<<{EL}>>>").replace("Claura wears","she wears")
    if ref=="soul": a=a.replace("CLAURA","the woman")
    img= "" if shot=="black" else BASE+STY[act]+", "+shot+" shot: "+a
    vid= "" if shot=="black" else f"{shot} shot, {a}. Subtle camera movement, {STY[act]}."
    model={"soul":"soul_2 (soul_id) -> keyframe","element":"nano_banana_pro / cinematic_studio_2_5 with element -> keyframe","none":"cinematic_studio_2_5 -> keyframe"}[ref]
    vmodel="seedance_2_0" if (ref!="none" and shot.startswith(("close","extreme","medium two","slow push"))) else "kling3_0"
    if shot=="black": vmodel="-"; model="-"
    out.append({"id":i,"act":act,"section":sec,"approx_start":t,"duration_s":d,"shot":shot,
      "claura_ref":ref,"soul_id":SOUL if ref=="soul" else None,"image_model":model,"video_model":vmodel,
      "action":act_txt.replace("<<<EL>>>","CLAURA"),"image_prompt":img,"video_prompt":vid})
json.dump(out,open("shotlist.json","w"),ensure_ascii=False,indent=1)
print(len(out), sum(x["duration_s"] for x in out))
