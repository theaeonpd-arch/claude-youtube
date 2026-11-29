# Main Cast (LOCKED descriptions — copy verbatim into prompts)

Status: READY (v1, all sheets complete). Art style: hand-drawn 2D storybook (see references/prompt-rules.md).

Images are NOT in the git repo (kept private). In a fresh session, ask the user
to re-upload the 10 sheets and save them into `characters/images/` with these names:
<name>-turnaround.webp and <name>-expressions.webp for huggle, pip, twinkle,
kindle, grandma-moonbun. If images are missing, generate from the LOCKED LOOK
text only after warning the user that consistency will be lower.

Reference images live in `characters/images/`. Sheet labels (names, "FRONT",
"HAPPY"...) are printed on the images: crop or mask them out before using an
image as a generation reference, so no text leaks into scenes.

## Huggle
- Role: main hero (makes the mistake, discovers the value)
- Species / type: bear cub
- Story age: 6
- Personality: warm, curious, a little impatient
- Catchphrase: "Huggle hugs make it better!"
- LOCKED LOOK: Huggle, a small chubby brown bear cub with fluffy textured fur, a dark brown curly tuft on top of his head, round ears with pink insides, a light tan muzzle with a small dark nose, small dark eyes with expressive brows, rosy pink cheeks, wearing short light-blue overalls with two dark-blue buttons and a pink heart patch on the bib, and a small round tail.
- Voice: ElevenLabs "Huggleberry ★ Huggle (Teddy Twinkle)" — library cartoon-boy voice; settings stability 0.3, similarity 0.8, style 0.45, speaker boost on. Avoid voices that imitate known characters.
- Reference images: characters/images/huggle-turnaround.webp (v2, corrected 2026-11-22: true 3/4 view), characters/images/huggle-expressions.webp
- Higgsfield character sheet / media ids: 0b764e7a-7d5b-47a3-a601-7dbdc0d29e34 (v2 turnaround, labels cropped). Old v1 ref 918bf517-24b7-43de-814e-bfabc4f17073 is retired.

## Pip
- Role: little sibling (star of courage episodes)
- Species / type: baby hedgehog
- Story age: 4
- Personality: shy, sweet, becomes brave
- Catchphrase: "I can try!"
- LOCKED LOOK: Pip, a tiny baby hedgehog with a big rounded mane of soft, fluffy orange-brown spikes framing his whole body, a light golden-tan face and body, a cream belly, round ears with pink insides, big dark eyes, a small brown nose, rosy cheeks, always wearing a small open coral-red vest.
- Distinguish from Huggle: Pip is smaller, lighter golden-tan, has the spiky mane and the coral-red vest; never draw Pip in overalls or Huggle with a vest.
- Voice: ElevenLabs "Huggleberry ★ Pip (Cooper)" (GsfuR3Wo2BACoxELWyEF) — soft, timid, androgynous library character voice; default settings
- Reference images: characters/images/pip-turnaround.webp, characters/images/pip-expressions.webp
- Higgsfield character sheet / media ids: (to be added)

## Twinkle
- Role: best friend (always has game ideas)
- Species / type: kitten
- Story age: 5
- Personality: cheerful, creative, a bit messy
- Catchphrase: "Ooh, I have an idea!"
- LOCKED LOOK: Twinkle, a golden-yellow kitten with pointed ears with pink insides, a cream muzzle and cream paw tips, a small brown nose, big dark eyes, rosy cheeks, a fluffy tail with a cream tip, wearing a simple sleeveless teal dress.
- Voice: ElevenLabs "Huggleberry ★ Twinkle" (Voice Design)
- Reference images: characters/images/twinkle-turnaround.webp, characters/images/twinkle-expressions.webp
- Higgsfield character sheet / media ids: (to be added)

## Kindle
- Role: song starter (flies in to start the value song every episode)
- Species / type: bumblebee
- Story age: 5
- Personality: helpful, quick, musical
- Catchphrase: "Buzz buzz, it's song time!"
- LOCKED LOOK: Kindle, a small round fuzzy honey-yellow bee with two wide dark-brown stripes on the lower body, two antennae with round brown tips, light mint translucent wings, big dark eyes, a small brown nose, rosy cheeks, a lavender bow tie, tiny brown feet, always hovering slightly above the ground.
- Voice: ElevenLabs "Huggleberry ★ Kindle" (Voice Design)
- Reference images: characters/images/kindle-turnaround.webp, characters/images/kindle-expressions.webp
- Higgsfield character sheet / media ids: (to be added)

## Grandma Moonbun
- Role: adult guide (asks questions instead of lecturing)
- Species / type: grandmother bunny
- Personality: calm, loving, patient
- Catchphrase: "What do you think, little one?"
- LOCKED LOOK: Grandma Moonbun, a gentle lavender-grey grandmother bunny with long upright ears with pink insides, a cream muzzle, a small dark nose, round thin wire glasses, rosy cheeks, wearing a soft sage-green cardigan with one large button over a cream dress, and a fluffy round tail.
- Voice: ElevenLabs "Huggleberry ★ Grandma Moonbun (Maria Moody)" — octogenarian grandmotherly storyteller (library)
- Reference images: characters/images/grandma-moonbun-turnaround.webp, characters/images/grandma-moonbun-expressions.webp
- Higgsfield character sheet / media ids: (to be added)

## Narrator
- Voice: ElevenLabs "Huggleberry ★ Narrator (Grandfather Joe)" — warm British grandfather storyteller; settings stability 0.3, similarity 0.8, style 0.45, speaker boost on
- Naming in ElevenLabs: ★ = locked cast, ? = candidate, × = unused.
- Note: ElevenLabs Voice Design blocks real-child voice prompts; use library "characters_animation" voices for kid characters.

## Color palette (approximate, sampled by eye)
| Character | Main | Accent |
|-----------|------|--------|
| Huggle | warm brown #9A5B34 | light blue #7FA7D9, heart pink #F28C8C |
| Pip | golden tan #E3A15A, spikes #C8763A | coral vest #E8826E |
| Twinkle | golden yellow #F2B33D | teal dress #4FB3A9 |
| Kindle | honey yellow #F2B830, stripes #5A3A22 | lavender bow #B39DDB, wings #CDEBE6 |
| Grandma Moonbun | lavender grey #B7A6CF | sage cardigan #8FA77A, cream #F3E9D2 |

Rules: never change a locked look between episodes. New outfits only as
explicit "special episode" variants recorded here. Max 3 characters per scene.
