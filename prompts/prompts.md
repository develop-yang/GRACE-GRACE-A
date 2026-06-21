# LLM Prompts for GRACE

This file contains the LLM prompts used to generate attribute descriptions for each of the **20 benchmark datasets**.

Each prompt follows a **four-perspective knowledge elicitation template**:
- **[CORE]** Definition and explanation of the value
- **[INDICATOR]** Functional characteristics the value implies
- **[PATTERN]** Typical patterns or contexts where the value occurs
- **[DISTINCTION]** How the value differs from alternatives

---

## 1. Zoo


### Prompt:

```
You are an expert in zoology and animal classification. Generate a comprehensive description for a categorical feature value.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in zoology.
[INDICATOR] 2-3 sentences: What characteristics or behaviors this value indicates.
[PATTERN] 2-3 sentences: Typical patterns or contexts where this value occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms
- NO obscure jargon - descriptions must be clear and understandable
- Give specific examples (animal names) where helpful

Here are ALL the feature-value pairs that need descriptions:

FEATURE: hair
- Value 0: does not have hair
- Value 1: has hair

FEATURE: feathers
- Value 0: does not have feathers
- Value 1: has feathers

FEATURE: eggs
- Value 0: does not lay eggs
- Value 1: lays eggs

FEATURE: milk
- Value 0: does not produce milk
- Value 1: produces milk

FEATURE: airborne
- Value 0: not airborne (cannot fly)
- Value 1: airborne (can fly)

FEATURE: aquatic
- Value 0: not aquatic
- Value 1: aquatic (lives in water)

FEATURE: predator
- Value 0: not a predator
- Value 1: is a predator

FEATURE: toothed
- Value 0: does not have teeth
- Value 1: has teeth

FEATURE: backbone
- Value 0: does not have backbone (invertebrate)
- Value 1: has backbone (vertebrate)

FEATURE: breathes
- Value 0: does not breathe air
- Value 1: breathes air

FEATURE: venomous
- Value 0: not venomous
- Value 1: venomous

FEATURE: fins
- Value 0: does not have fins
- Value 1: has fins

FEATURE: legs
- Value 0: has 0 legs
- Value 2: has 2 legs
- Value 4: has 4 legs
- Value 5: has 5 legs
- Value 6: has 6 legs
- Value 8: has 8 legs

FEATURE: tail
- Value 0: does not have tail
- Value 1: has tail

FEATURE: domestic
- Value 0: not domestic (wild animal)
- Value 1: domestic animal

FEATURE: catsize
- Value 0: not cat-sized (smaller or larger)
- Value 1: cat-sized

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "hair_0", "hair_1") and the value is the complete description string.

{
  "hair_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hair_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  ...
}

Generate descriptions for ALL 36 feature-value pairs listed above.
```

---

---

## 2. Soybean (Large)


### Prompt:

```
You are an expert plant pathologist specializing in soybean diseases, crop diagnostics, and agricultural disease management. Generate comprehensive descriptions for categorical feature values used in diagnosing various soybean plant diseases and disorders.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in soybean disease diagnosis.
[INDICATOR] 2-3 sentences: What this value indicates about potential disease types or plant health conditions.
[PATTERN] 2-3 sentences: Typical disease patterns or diagnostic contexts where this value occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms
- NO obscure jargon - descriptions should be understandable to agricultural students and farmers
- Give specific examples of soybean diseases where helpful
- The "?" value represents missing or unknown data that was not recorded during observation

Here are ALL the feature-value pairs that need descriptions:

=== ENVIRONMENTAL AND TEMPORAL FACTORS ===

FEATURE: date (planting date/month)
- Value 0: April
- Value 1: May
- Value 2: June
- Value 3: July
- Value 4: August
- Value 5: September
- Value 6: October
- Value ?: missing - planting date was not recorded

FEATURE: plant_stand (plant population density)
- Value 0: normal - standard plant population
- Value 1: less than normal - reduced plant stand
- Value ?: missing - plant stand was not assessed

FEATURE: precip (precipitation level)
- Value 0: less than normal precipitation
- Value 1: normal precipitation
- Value 2: greater than normal precipitation
- Value ?: missing - precipitation data not available

FEATURE: temp (temperature conditions)
- Value 0: less than normal temperature
- Value 1: normal temperature
- Value 2: greater than normal temperature
- Value ?: missing - temperature data not available

FEATURE: hail (hail damage occurrence)
- Value 0: no hail damage
- Value 1: hail damage present
- Value ?: missing - hail occurrence not recorded

FEATURE: crop_hist (crop history/rotation pattern)
- Value 0: disease history - previous disease occurrence in field
- Value 1: same crop for 2 years - soybeans planted consecutively
- Value 2: same crop for 3 years - soybeans planted 3 consecutive years
- Value 3: same crop for 4 or more years - continuous soybean cropping
- Value ?: missing - crop history unknown

FEATURE: area_damaged (extent of field damage)
- Value 0: scattered damage - isolated affected areas
- Value 1: low areas affected - damage in low-lying field regions
- Value 2: upper areas affected - damage in elevated field regions
- Value 3: whole field affected - widespread damage throughout
- Value ?: missing - damage extent not assessed

FEATURE: severity (disease severity level)
- Value 0: minor severity
- Value 1: moderate severity (potentially fatal)
- Value 2: severe (plant death likely)
- Value ?: missing - severity not assessed

FEATURE: seed_tmt (seed treatment applied)
- Value 0: no seed treatment
- Value 1: fungicide seed treatment
- Value 2: other seed treatment
- Value ?: missing - seed treatment information unknown

FEATURE: germination (germination success rate)
- Value 0: 90-100% germination - excellent
- Value 1: 80-89% germination - good
- Value 2: less than 80% germination - poor
- Value ?: missing - germination rate not recorded

=== PLANT GROWTH CHARACTERISTICS ===

FEATURE: plant_growth (overall plant growth status)
- Value 0: normal growth
- Value 1: abnormal growth
- Value ?: missing - growth status not assessed

FEATURE: leaves (leaf condition present)
- Value 0: normal leaves
- Value 1: abnormal leaves
(Note: This feature has no missing values in the dataset)

=== LEAF SYMPTOMS ===

FEATURE: leafspots_halo (halo around leaf spots)
- Value 0: absent - no halo present
- Value 1: yellow-green halo
- Value 2: no yellow-green halo but spots present
- Value ?: missing - leaf spot halo not assessed

FEATURE: leafspots_marg (leaf spot margin characteristics)
- Value 0: without water-soaked margin
- Value 1: water-soaked margin present
- Value 2: no water-soaked margin
- Value ?: missing - margin characteristics not assessed

FEATURE: leafspot_size (size of leaf spots)
- Value 0: less than 1/8 inch diameter
- Value 1: greater than 1/8 inch diameter
- Value 2: no leaf spots present
- Value ?: missing - leaf spot size not measured

FEATURE: leaf_shred (leaf shredding/tearing)
- Value 0: absent - no shredding
- Value 1: present - leaf shredding observed
- Value ?: missing - shredding status not assessed

FEATURE: leaf_malf (leaf malformation)
- Value 0: absent - no malformation
- Value 1: present - leaf malformation observed
- Value ?: missing - malformation status not assessed

FEATURE: leaf_mild (leaf mildew presence)
- Value 0: absent - no mildew
- Value 1: upper leaf surface mildew
- Value 2: lower leaf surface mildew
- Value ?: missing - mildew status not assessed

=== STEM SYMPTOMS ===

FEATURE: stem (stem condition)
- Value 0: normal stem
- Value 1: abnormal stem
- Value ?: missing - stem condition not assessed

FEATURE: lodging (plant lodging/falling over)
- Value 0: no lodging - plants upright
- Value 1: lodging present - plants fallen
- Value ?: missing - lodging status not assessed

FEATURE: stem_cankers (stem canker presence and location)
- Value 0: absent - no cankers
- Value 1: below soil line cankers
- Value 2: above soil line cankers
- Value 3: above second node cankers
- Value ?: missing - canker status not assessed

FEATURE: canker_lesion (canker lesion color)
- Value 0: dull brown lesion
- Value 1: dark brown-black lesion
- Value 2: tan lesion
- Value 3: no canker present
- Value ?: missing - lesion color not assessed

FEATURE: fruiting_bodies (fungal fruiting bodies on stem)
- Value 0: absent - no fruiting bodies
- Value 1: present - fruiting bodies observed
- Value ?: missing - fruiting body status not assessed

FEATURE: external_decay (external stem decay)
- Value 0: absent - no external decay
- Value 1: firm external decay
- Value ?: missing - decay status not assessed

FEATURE: mycelium (visible fungal mycelium)
- Value 0: absent - no mycelium visible
- Value 1: present - mycelium visible
- Value ?: missing - mycelium status not assessed

FEATURE: int_discolor (internal stem discoloration)
- Value 0: none - no internal discoloration
- Value 1: brown internal discoloration
- Value 2: black internal discoloration
- Value ?: missing - internal discoloration not assessed

FEATURE: sclerotia (fungal sclerotia presence)
- Value 0: absent - no sclerotia
- Value 1: present - sclerotia observed
- Value ?: missing - sclerotia status not assessed

=== FRUIT AND SEED SYMPTOMS ===

FEATURE: fruit_pods (pod condition)
- Value 0: normal pods
- Value 1: diseased pods
- Value 2: few pods present
- Value 3: pods not yet developed
- Value ?: missing - pod condition not assessed

FEATURE: fruit_spots (spots on fruit/pods)
- Value 0: absent - no spots
- Value 1: colored spots present
- Value 2: brown spots with water-soaked margin
- Value 4: distorted or abnormal spots
- Value ?: missing - fruit spot status not assessed

FEATURE: seed (seed condition)
- Value 0: normal seed
- Value 1: abnormal seed
- Value ?: missing - seed condition not assessed

FEATURE: mold_growth (mold on seeds)
- Value 0: absent - no mold
- Value 1: present - mold growth observed
- Value ?: missing - mold status not assessed

FEATURE: seed_discolor (seed discoloration)
- Value 0: absent - normal seed color
- Value 1: present - seed discoloration observed
- Value ?: missing - discoloration status not assessed

FEATURE: seed_size (seed size)
- Value 0: normal size
- Value 1: less than normal size
- Value ?: missing - seed size not assessed

FEATURE: shriveling (seed shriveling)
- Value 0: absent - no shriveling
- Value 1: present - seeds shriveled
- Value ?: missing - shriveling status not assessed

=== ROOT SYMPTOMS ===

FEATURE: roots (root condition)
- Value 0: normal roots
- Value 1: rotted roots
- Value 2: galls or cysts on roots
- Value ?: missing - root condition not assessed

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "date_0", "precip_?", "leaves_1") and the value is the complete description string.

{
  "date_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "date_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "date_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "date_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "date_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "date_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "date_6": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "date_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "plant_stand_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "plant_stand_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "plant_stand_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "precip_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "precip_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "precip_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "precip_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "temp_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "temp_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "temp_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "temp_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hail_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hail_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hail_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "crop_hist_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "crop_hist_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "crop_hist_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "crop_hist_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "crop_hist_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "area_damaged_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "area_damaged_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "area_damaged_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "area_damaged_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "area_damaged_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "severity_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "severity_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "severity_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "severity_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_tmt_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_tmt_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_tmt_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_tmt_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "germination_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "germination_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "germination_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "germination_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "plant_growth_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "plant_growth_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "plant_growth_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaves_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaves_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspots_halo_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspots_halo_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspots_halo_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspots_halo_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspots_marg_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspots_marg_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspots_marg_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspots_marg_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspot_size_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspot_size_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspot_size_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leafspot_size_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_shred_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_shred_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_shred_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_malf_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_malf_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_malf_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_mild_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_mild_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_mild_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "leaf_mild_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "stem_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "stem_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "stem_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "lodging_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "lodging_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "lodging_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "stem_cankers_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "stem_cankers_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "stem_cankers_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "stem_cankers_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "stem_cankers_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "canker_lesion_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "canker_lesion_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "canker_lesion_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "canker_lesion_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "canker_lesion_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruiting_bodies_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruiting_bodies_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruiting_bodies_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "external_decay_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "external_decay_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "external_decay_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mycelium_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mycelium_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mycelium_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "int_discolor_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "int_discolor_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "int_discolor_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "int_discolor_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sclerotia_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sclerotia_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sclerotia_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_pods_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_pods_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_pods_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_pods_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_pods_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_spots_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_spots_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_spots_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_spots_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fruit_spots_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mold_growth_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mold_growth_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mold_growth_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_discolor_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_discolor_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_discolor_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_size_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_size_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "seed_size_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "shriveling_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "shriveling_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "shriveling_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "roots_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "roots_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "roots_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "roots_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 132 feature-value pairs listed above.
```

---

---

## 3. Lymphography


### Prompt:

```
You are an expert in medical imaging and lymphatic system pathology. Generate comprehensive descriptions for categorical feature values used in lymphography diagnosis.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in lymphography.
[INDICATOR] 2-3 sentences: What diagnostic characteristics this value indicates.
[PATTERN] 2-3 sentences: Typical patterns or conditions where this value occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms
- NO obscure jargon - descriptions must be clear
- Describe what is actually observed in the imaging

Here are ALL the feature-value pairs that need descriptions:

FEATURE: lymphatics (lymphatic vessel appearance)
- Value 1: normal lymphatics
- Value 2: arched lymphatics
- Value 3: deformed lymphatics
- Value 4: displaced lymphatics

FEATURE: block-of-affere (blockage of afferent lymphatics)
- Value 1: no blockage
- Value 2: blockage present

FEATURE: bl-of-lymph-c (blockage of lymph node cortex)
- Value 1: no blockage
- Value 2: blockage present

FEATURE: bl-of-lymph-s (blockage of lymph node sinus)
- Value 1: no blockage
- Value 2: blockage present

FEATURE: by-pass (lymphatic bypass)
- Value 1: no bypass
- Value 2: bypass present

FEATURE: extravasates (lymphatic extravasation)
- Value 1: no extravasation
- Value 2: extravasation present

FEATURE: regeneration-of (regeneration of lymphatics)
- Value 1: no regeneration
- Value 2: regeneration present

FEATURE: early-uptake-in (early uptake in lymph nodes)
- Value 1: no early uptake
- Value 2: early uptake present

FEATURE: lym-nodes-dimin (diminished lymph nodes)
- Value 1: no diminution
- Value 2: diminution present
- Value 3: severely diminished

FEATURE: lym-nodes-enlar (enlarged lymph nodes)
- Value 1: no enlargement
- Value 2: enlargement present
- Value 3: severely enlarged
- Value 4: extremely enlarged

FEATURE: changes-in-lym (changes in lymph node appearance)
- Value 1: bean-shaped (normal)
- Value 2: oval-shaped
- Value 3: round-shaped

FEATURE: defect-in-node (defect in lymph node filling)
- Value 1: no defect
- Value 2: lacunar defect
- Value 3: lacunar marginal defect
- Value 4: lacunar central defect

FEATURE: changes-in-node (changes in lymph node structure)
- Value 1: no changes
- Value 2: lacunar changes
- Value 3: lacunar marginal changes
- Value 4: lacunar central changes

FEATURE: changes-in-stru (changes in overall structure)
- Value 1: no structural changes
- Value 2: grainy structure
- Value 3: drop-like structure
- Value 4: coarse structure
- Value 5: diluted structure
- Value 6: reticular structure
- Value 7: stripped structure
- Value 8: faint structure

FEATURE: special-forms (special morphological forms)
- Value 1: no special forms
- Value 2: chalices form
- Value 3: vesicles form

FEATURE: dislocation-of (dislocation of lymph nodes)
- Value 1: no dislocation
- Value 2: dislocation present

FEATURE: exclusion-of-no (exclusion of lymph nodes from contrast)
- Value 1: no exclusion
- Value 2: exclusion present

FEATURE: no-of-nodes-in (number of nodes involved)
- Value 1: 0-9 nodes
- Value 2: 10-19 nodes
- Value 3: 20-29 nodes
- Value 4: 30-39 nodes
- Value 5: 40-49 nodes
- Value 6: 50-59 nodes
- Value 7: 60-69 nodes
- Value 8: 70 or more nodes

OUTPUT FORMAT: Return a JSON object:

{
  "lymphatics_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  ...
}

Generate descriptions for ALL 58 feature-value pairs listed above.
```

---

---

## 4. Breast Cancer


### Prompt:

```
You are an expert oncologist specializing in breast cancer prognosis, tumor pathology, and cancer recurrence prediction. Generate comprehensive descriptions for categorical feature values used in predicting breast cancer recurrence after treatment.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in breast cancer prognosis.
[INDICATOR] 2-3 sentences: What this value indicates about recurrence risk or patient outcomes.
[PATTERN] 2-3 sentences: Typical clinical patterns or patient profiles where this value occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "lymph nodes" not "LN", write "degree of malignancy" not "DoM")
- NO obscure jargon - descriptions should be understandable to patients and general healthcare providers
- Give specific clinical examples where helpful
- The "?" value represents missing or unknown data that was not recorded during clinical assessment

Here are ALL the feature-value pairs that need descriptions:

=== PATIENT DEMOGRAPHICS ===

FEATURE: age (patient age at diagnosis, in 10-year ranges)
- Value 10-19: patient aged 10-19 years
- Value 20-29: patient aged 20-29 years
- Value 30-39: patient aged 30-39 years
- Value 40-49: patient aged 40-49 years
- Value 50-59: patient aged 50-59 years
- Value 60-69: patient aged 60-69 years
- Value 70-79: patient aged 70-79 years
- Value 80-89: patient aged 80-89 years
- Value 90-99: patient aged 90-99 years

FEATURE: menopause (menopausal status at time of diagnosis)
- Value lt40: premenopausal and age less than 40 years
- Value ge40: postmenopausal and age greater than or equal to 40 years
- Value premeno: premenopausal regardless of age

=== TUMOR CHARACTERISTICS ===

FEATURE: tumor-size (size of the tumor in millimeters, in 5mm ranges)
- Value 0-4: tumor size 0-4 millimeters
- Value 5-9: tumor size 5-9 millimeters
- Value 10-14: tumor size 10-14 millimeters
- Value 15-19: tumor size 15-19 millimeters
- Value 20-24: tumor size 20-24 millimeters
- Value 25-29: tumor size 25-29 millimeters
- Value 30-34: tumor size 30-34 millimeters
- Value 35-39: tumor size 35-39 millimeters
- Value 40-44: tumor size 40-44 millimeters
- Value 45-49: tumor size 45-49 millimeters
- Value 50-54: tumor size 50-54 millimeters
- Value 55-59: tumor size 55-59 millimeters

FEATURE: deg-malig (degree of malignancy - histological grade of tumor)
- Value 1: grade 1 - low degree of malignancy (well differentiated)
- Value 2: grade 2 - intermediate degree of malignancy (moderately differentiated)
- Value 3: grade 3 - high degree of malignancy (poorly differentiated)

=== LYMPH NODE INVOLVEMENT ===

FEATURE: inv-nodes (number of axillary lymph nodes with metastatic involvement, in ranges)
- Value 0-2: 0 to 2 involved lymph nodes
- Value 3-5: 3 to 5 involved lymph nodes
- Value 6-8: 6 to 8 involved lymph nodes
- Value 9-11: 9 to 11 involved lymph nodes
- Value 12-14: 12 to 14 involved lymph nodes
- Value 15-17: 15 to 17 involved lymph nodes
- Value 18-20: 18 to 20 involved lymph nodes
- Value 21-23: 21 to 23 involved lymph nodes
- Value 24-26: 24 to 26 involved lymph nodes
- Value 27-29: 27 to 29 involved lymph nodes
- Value 30-32: 30 to 32 involved lymph nodes
- Value 33-35: 33 to 35 involved lymph nodes
- Value 36-39: 36 to 39 involved lymph nodes

FEATURE: node-caps (penetration of tumor through lymph node capsule)
- Value yes: tumor has penetrated through lymph node capsule (extracapsular extension present)
- Value no: tumor has not penetrated through lymph node capsule (contained within nodes)
- Value ?: missing - lymph node capsule status was not assessed or recorded

=== TUMOR LOCATION ===

FEATURE: breast (affected breast laterality)
- Value left: tumor located in left breast
- Value right: tumor located in right breast

FEATURE: breast-quad (quadrant of breast where tumor is located)
- Value left_up: left upper quadrant (outer upper region of left breast)
- Value left_low: left lower quadrant (outer lower region of left breast)
- Value right_up: right upper quadrant (outer upper region of right breast)
- Value right_low: right lower quadrant (outer lower region of right breast)
- Value central: central region (near the nipple/areola area)
- Value ?: missing - tumor quadrant location was not recorded

=== TREATMENT INFORMATION ===

FEATURE: irradiat (whether patient received radiation therapy)
- Value yes: patient received radiation therapy as part of treatment
- Value no: patient did not receive radiation therapy

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "age_30-39", "menopause_premeno", "node-caps_?") and the value is the complete description string.

{
  "age_10-19": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_20-29": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_30-39": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_40-49": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_50-59": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_60-69": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_70-79": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_80-89": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_90-99": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "menopause_lt40": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "menopause_ge40": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "menopause_premeno": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_0-4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_5-9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_10-14": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_15-19": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_20-24": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_25-29": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_30-34": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_35-39": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_40-44": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_45-49": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_50-54": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tumor-size_55-59": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "deg-malig_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "deg-malig_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "deg-malig_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_0-2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_3-5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_6-8": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_9-11": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_12-14": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_15-17": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_18-20": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_21-23": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_24-26": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_27-29": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_30-32": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_33-35": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inv-nodes_36-39": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "node-caps_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "node-caps_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "node-caps_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "breast_left": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "breast_right": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "breast-quad_left_up": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "breast-quad_left_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "breast-quad_right_up": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "breast-quad_right_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "breast-quad_central": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "breast-quad_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "irradiat_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "irradiat_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 54 feature-value pairs listed above.
```

---

---

## 5. Car Evaluation


### Prompt:

```
You are an expert in automotive engineering and vehicle evaluation. Generate comprehensive descriptions for categorical feature values used in car acceptability assessment.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in vehicle evaluation.
[INDICATOR] 2-3 sentences: What characteristics this value indicates about the vehicle.
[PATTERN] 2-3 sentences: Typical patterns or market contexts where this value occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "Manufacturer's Suggested Retail Price" not "MSRP")
- NO obscure industry jargon
- Use specific examples and price ranges where helpful

Here are ALL the feature-value pairs that need descriptions:

FEATURE: buying (buying price)
- Value vhigh: very high buying price
- Value high: high buying price
- Value med: medium buying price
- Value low: low buying price

FEATURE: maint (maintenance cost)
- Value vhigh: very high maintenance cost
- Value high: high maintenance cost
- Value med: medium maintenance cost
- Value low: low maintenance cost

FEATURE: doors (number of doors)
- Value 2: 2 doors
- Value 3: 3 doors
- Value 4: 4 doors
- Value 5more: 5 or more doors

FEATURE: persons (passenger capacity)
- Value 2: 2 persons capacity
- Value 4: 4 persons capacity
- Value more: more than 4 persons capacity

FEATURE: lug_boot (luggage boot size)
- Value small: small luggage boot
- Value med: medium luggage boot
- Value big: big luggage boot

FEATURE: safety (estimated safety)
- Value low: low safety rating
- Value med: medium safety rating
- Value high: high safety rating

OUTPUT FORMAT: Return a JSON object:

{
  "buying_vhigh": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  ...
}

Generate descriptions for ALL 21 feature-value pairs listed above.
```

---

---

## 6. Dermatology

------

### Prompt:

```
You are an expert dermatologist and dermatopathologist specializing in the differential diagnosis of erythemato-squamous diseases. Generate comprehensive descriptions for categorical feature values used in diagnosing six types of skin conditions: psoriasis, seborrheic dermatitis, lichen planus, pityriasis rosea, chronic dermatitis, and pityriasis rubra pilaris.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in dermatological diagnosis.
[INDICATOR] 2-3 sentences: What this value indicates about potential disease types or skin condition characteristics.
[PATTERN] 2-3 sentences: Typical disease patterns or diagnostic contexts where this value occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "polymorphonuclear leukocyte" not "PNL")
- NO obscure jargon - descriptions should be understandable to medical students and general practitioners
- Give specific examples of which skin diseases are associated with each finding
- The severity scale is: 0 = absent, 1 = mild, 2 = moderate, 3 = severe/marked
- The "?" value represents missing or unknown data that was not recorded during examination

Here are ALL the feature-value pairs that need descriptions:

=== CLINICAL FEATURES (observed during physical examination) ===

FEATURE: erythema (skin redness due to inflammation)
- Value 0: absent - no redness observed
- Value 1: mild redness
- Value 2: moderate redness
- Value 3: severe/marked redness

FEATURE: scaling (flaking or peeling of skin surface)
- Value 0: absent - no scaling observed
- Value 1: mild scaling
- Value 2: moderate scaling
- Value 3: severe/heavy scaling

FEATURE: definite_borders (clarity of lesion boundaries)
- Value 0: absent - borders unclear or diffuse
- Value 1: mildly defined borders
- Value 2: moderately defined borders
- Value 3: sharply defined borders

FEATURE: itching (patient-reported pruritus)
- Value 0: absent - no itching
- Value 1: mild itching
- Value 2: moderate itching
- Value 3: severe itching

FEATURE: koebner_phenomenon (lesions appearing at sites of skin trauma)
- Value 0: absent - no koebner phenomenon
- Value 1: mild/occasional occurrence
- Value 2: moderate occurrence
- Value 3: marked/frequent occurrence

FEATURE: polygonal_papules (multi-sided raised skin lesions)
- Value 0: absent - no polygonal papules
- Value 1: few polygonal papules
- Value 2: moderate number of polygonal papules
- Value 3: numerous polygonal papules

FEATURE: follicular_papules (papules centered on hair follicles)
- Value 0: absent - no follicular papules
- Value 1: few follicular papules
- Value 2: moderate number of follicular papules
- Value 3: numerous follicular papules

FEATURE: oral_mucosal_involvement (lesions in mouth/oral cavity)
- Value 0: absent - no oral involvement
- Value 1: mild oral involvement
- Value 2: moderate oral involvement
- Value 3: severe oral involvement

FEATURE: knee_and_elbow_involvement (lesions on extensor surfaces)
- Value 0: absent - no knee/elbow involvement
- Value 1: mild involvement
- Value 2: moderate involvement
- Value 3: severe involvement

FEATURE: scalp_involvement (lesions on the scalp)
- Value 0: absent - no scalp involvement
- Value 1: mild scalp involvement
- Value 2: moderate scalp involvement
- Value 3: severe scalp involvement

FEATURE: family_history (genetic predisposition indicator)
- Value 0: negative - no family history of erythemato-squamous diseases
- Value 1: positive - family history present

FEATURE: age (patient age in years)
- Value ?: missing - age was not recorded during examination

=== HISTOPATHOLOGICAL FEATURES (observed in skin biopsy under microscope) ===

FEATURE: melanin_incontinence (melanin pigment leakage into dermis)
- Value 0: absent - no melanin incontinence
- Value 1: mild melanin incontinence
- Value 2: moderate melanin incontinence
- Value 3: marked melanin incontinence

FEATURE: eosinophils_in_the_infiltrate (eosinophil white blood cells in inflammatory infiltrate)
- Value 0: absent - no eosinophils seen
- Value 1: few eosinophils present
- Value 2: moderate eosinophils present

FEATURE: PNL_infiltrate (polymorphonuclear leukocyte infiltration)
- Value 0: absent - no polymorphonuclear leukocyte infiltrate
- Value 1: mild infiltrate
- Value 2: moderate infiltrate
- Value 3: marked infiltrate

FEATURE: fibrosis_of_the_papillary_dermis (scarring in upper dermis)
- Value 0: absent - no fibrosis
- Value 1: mild fibrosis
- Value 2: moderate fibrosis
- Value 3: marked fibrosis

FEATURE: exocytosis (inflammatory cells migrating into epidermis)
- Value 0: absent - no exocytosis
- Value 1: mild exocytosis
- Value 2: moderate exocytosis
- Value 3: marked exocytosis

FEATURE: acanthosis (thickening of the epidermis)
- Value 0: absent - no acanthosis
- Value 1: mild acanthosis
- Value 2: moderate acanthosis
- Value 3: marked acanthosis

FEATURE: hyperkeratosis (thickening of the stratum corneum)
- Value 0: absent - no hyperkeratosis
- Value 1: mild hyperkeratosis
- Value 2: moderate hyperkeratosis
- Value 3: marked hyperkeratosis

FEATURE: parakeratosis (retention of nuclei in stratum corneum)
- Value 0: absent - no parakeratosis
- Value 1: mild parakeratosis
- Value 2: moderate parakeratosis
- Value 3: marked parakeratosis

FEATURE: clubbing_of_the_rete_ridges (widening of epidermal projections)
- Value 0: absent - no clubbing
- Value 1: mild clubbing
- Value 2: moderate clubbing
- Value 3: marked clubbing

FEATURE: elongation_of_the_rete_ridges (lengthening of epidermal projections)
- Value 0: absent - no elongation
- Value 1: mild elongation
- Value 2: moderate elongation
- Value 3: marked elongation

FEATURE: thinning_of_the_suprapapillary_epidermis (reduced thickness above dermal papillae)
- Value 0: absent - no thinning
- Value 1: mild thinning
- Value 2: moderate thinning
- Value 3: marked thinning

FEATURE: spongiform_pustule (collections of neutrophils in epidermis)
- Value 0: absent - no spongiform pustules
- Value 1: rare spongiform pustules
- Value 2: occasional spongiform pustules
- Value 3: frequent spongiform pustules

FEATURE: munro_microabcess (small collections of neutrophils in stratum corneum)
- Value 0: absent - no Munro microabscesses
- Value 1: rare microabscesses
- Value 2: occasional microabscesses
- Value 3: frequent microabscesses

FEATURE: focal_hypergranulosis (localized thickening of granular layer)
- Value 0: absent - no focal hypergranulosis
- Value 1: mild focal hypergranulosis
- Value 2: moderate focal hypergranulosis
- Value 3: marked focal hypergranulosis

FEATURE: disappearance_of_the_granular_layer (loss of stratum granulosum)
- Value 0: absent - granular layer intact
- Value 1: mild disappearance
- Value 2: moderate disappearance
- Value 3: complete or near-complete disappearance

FEATURE: vacuolisation_and_damage_of_basal_layer (degeneration of basal keratinocytes)
- Value 0: absent - no basal layer damage
- Value 1: mild vacuolisation
- Value 2: moderate vacuolisation and damage
- Value 3: severe vacuolisation and damage

FEATURE: spongiosis (intercellular edema in epidermis)
- Value 0: absent - no spongiosis
- Value 1: mild spongiosis
- Value 2: moderate spongiosis
- Value 3: marked spongiosis

FEATURE: saw_tooth_appearance_of_retes (irregular, pointed rete ridges)
- Value 0: absent - no saw-tooth appearance
- Value 1: mild saw-tooth pattern
- Value 2: moderate saw-tooth pattern
- Value 3: marked saw-tooth pattern

FEATURE: follicular_horn_plug (keratin plugging of hair follicles)
- Value 0: absent - no follicular horn plugs
- Value 1: few horn plugs
- Value 2: moderate horn plugs
- Value 3: numerous horn plugs

FEATURE: perifollicular_parakeratosis (parakeratosis around hair follicles)
- Value 0: absent - no perifollicular parakeratosis
- Value 1: mild perifollicular parakeratosis
- Value 2: moderate perifollicular parakeratosis
- Value 3: marked perifollicular parakeratosis

FEATURE: inflammatory_mononuclear_infiltrate (lymphocyte/monocyte infiltration)
- Value 0: absent - no mononuclear infiltrate
- Value 1: mild infiltrate
- Value 2: moderate infiltrate
- Value 3: dense infiltrate

FEATURE: band_like_infiltrate (horizontal band of inflammatory cells at dermal-epidermal junction)
- Value 0: absent - no band-like infiltrate
- Value 1: mild band-like infiltrate
- Value 2: moderate band-like infiltrate
- Value 3: dense band-like infiltrate

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "erythema_0", "family_history_1", "age_?") and the value is the complete description string.

{
  "erythema_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "erythema_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "erythema_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "erythema_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "scaling_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "scaling_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "scaling_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "scaling_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "definite_borders_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "definite_borders_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "definite_borders_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "definite_borders_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "itching_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "itching_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "itching_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "itching_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "koebner_phenomenon_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "koebner_phenomenon_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "koebner_phenomenon_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "koebner_phenomenon_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "polygonal_papules_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "polygonal_papules_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "polygonal_papules_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "polygonal_papules_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "follicular_papules_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "follicular_papules_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "follicular_papules_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "follicular_papules_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "oral_mucosal_involvement_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "oral_mucosal_involvement_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "oral_mucosal_involvement_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "oral_mucosal_involvement_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "knee_and_elbow_involvement_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "knee_and_elbow_involvement_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "knee_and_elbow_involvement_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "knee_and_elbow_involvement_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "scalp_involvement_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "scalp_involvement_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "scalp_involvement_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "scalp_involvement_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "family_history_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "family_history_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "melanin_incontinence_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "melanin_incontinence_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "melanin_incontinence_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "melanin_incontinence_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "eosinophils_in_the_infiltrate_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "eosinophils_in_the_infiltrate_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "eosinophils_in_the_infiltrate_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "PNL_infiltrate_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "PNL_infiltrate_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "PNL_infiltrate_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "PNL_infiltrate_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fibrosis_of_the_papillary_dermis_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fibrosis_of_the_papillary_dermis_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fibrosis_of_the_papillary_dermis_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fibrosis_of_the_papillary_dermis_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "exocytosis_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "exocytosis_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "exocytosis_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "exocytosis_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "acanthosis_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "acanthosis_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "acanthosis_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "acanthosis_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hyperkeratosis_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hyperkeratosis_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hyperkeratosis_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hyperkeratosis_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "parakeratosis_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "parakeratosis_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "parakeratosis_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "parakeratosis_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "clubbing_of_the_rete_ridges_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "clubbing_of_the_rete_ridges_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "clubbing_of_the_rete_ridges_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "clubbing_of_the_rete_ridges_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "elongation_of_the_rete_ridges_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "elongation_of_the_rete_ridges_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "elongation_of_the_rete_ridges_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "elongation_of_the_rete_ridges_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thinning_of_the_suprapapillary_epidermis_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thinning_of_the_suprapapillary_epidermis_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thinning_of_the_suprapapillary_epidermis_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thinning_of_the_suprapapillary_epidermis_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spongiform_pustule_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spongiform_pustule_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spongiform_pustule_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spongiform_pustule_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "munro_microabcess_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "munro_microabcess_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "munro_microabcess_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "munro_microabcess_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "focal_hypergranulosis_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "focal_hypergranulosis_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "focal_hypergranulosis_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "focal_hypergranulosis_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "disappearance_of_the_granular_layer_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "disappearance_of_the_granular_layer_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "disappearance_of_the_granular_layer_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "disappearance_of_the_granular_layer_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "vacuolisation_and_damage_of_basal_layer_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "vacuolisation_and_damage_of_basal_layer_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "vacuolisation_and_damage_of_basal_layer_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "vacuolisation_and_damage_of_basal_layer_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spongiosis_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spongiosis_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spongiosis_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spongiosis_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "saw_tooth_appearance_of_retes_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "saw_tooth_appearance_of_retes_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "saw_tooth_appearance_of_retes_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "saw_tooth_appearance_of_retes_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "follicular_horn_plug_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "follicular_horn_plug_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "follicular_horn_plug_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "follicular_horn_plug_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "perifollicular_parakeratosis_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "perifollicular_parakeratosis_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "perifollicular_parakeratosis_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "perifollicular_parakeratosis_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inflammatory_mononuclear_infiltrate_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inflammatory_mononuclear_infiltrate_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inflammatory_mononuclear_infiltrate_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "inflammatory_mononuclear_infiltrate_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "band_like_infiltrate_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "band_like_infiltrate_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "band_like_infiltrate_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "band_like_infiltrate_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 130 feature-value pairs listed above.
```

---

## 7. Primary Tumor

------

### Prompt:

```
You are an expert oncologist specializing in cancer diagnosis, metastatic disease patterns, and tumor origin identification. Generate comprehensive descriptions for categorical feature values used in primary tumor localization systems for metastatic cancer of unknown primary.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in oncological diagnosis.
[INDICATOR] 2-3 sentences: What this value indicates about potential primary tumor locations or cancer characteristics.
[PATTERN] 2-3 sentences: Typical clinical patterns or diagnostic contexts where this value occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "computed tomography" not "CT", "positron emission tomography" not "PET")
- NO obscure jargon - descriptions should be understandable to medical students and general practitioners
- Give specific examples of cancer types where helpful
- The "?" value represents missing or unknown data that was not recorded during the clinical examination

Here are ALL the feature-value pairs that need descriptions:

=== PATIENT DEMOGRAPHIC FACTORS ===

FEATURE: age (patient age group)
- Value <30: patient is younger than 30 years old
- Value 30-59: patient is between 30 and 59 years old
- Value >=60: patient is 60 years old or older

FEATURE: sex (patient biological sex)
- Value male: patient is male
- Value female: patient is female
- Value ?: missing - patient sex was not recorded

=== HISTOLOGICAL CHARACTERISTICS ===

FEATURE: histologic-type (histological classification of tumor cells)
- Value epidermoid: epidermoid (squamous cell) carcinoma type
- Value adeno: adenocarcinoma type
- Value anaplastic: anaplastic (undifferentiated) carcinoma type
- Value ?: missing - histological type was not determined or recorded

FEATURE: degree-of-diffe (degree of cellular differentiation)
- Value well: well-differentiated tumor cells
- Value fairly: fairly (moderately) differentiated tumor cells
- Value poorly: poorly differentiated tumor cells
- Value ?: missing - differentiation degree was not assessed or recorded

=== DISTANT ORGAN METASTASIS STATUS ===

FEATURE: bone (metastasis to bone)
- Value yes: bone metastasis is present
- Value no: no bone metastasis detected

FEATURE: bone-marrow (metastasis to bone marrow)
- Value yes: bone marrow metastasis is present
- Value no: no bone marrow metastasis detected

FEATURE: lung (metastasis to lung)
- Value yes: lung metastasis is present
- Value no: no lung metastasis detected

FEATURE: pleura (metastasis to pleura - lung lining)
- Value yes: pleural metastasis is present
- Value no: no pleural metastasis detected

FEATURE: peritoneum (metastasis to peritoneum - abdominal lining)
- Value yes: peritoneal metastasis is present
- Value no: no peritoneal metastasis detected

FEATURE: liver (metastasis to liver)
- Value yes: liver metastasis is present
- Value no: no liver metastasis detected

FEATURE: brain (metastasis to brain)
- Value yes: brain metastasis is present
- Value no: no brain metastasis detected

FEATURE: skin (metastasis to skin)
- Value yes: skin metastasis is present
- Value no: no skin metastasis detected
- Value ?: missing - skin metastasis status was not assessed or recorded

=== LYMPH NODE METASTASIS STATUS ===

FEATURE: neck (metastasis to neck lymph nodes)
- Value yes: neck lymph node metastasis is present
- Value no: no neck lymph node metastasis detected

FEATURE: supraclavicular (metastasis to supraclavicular lymph nodes - above collarbone)
- Value yes: supraclavicular lymph node metastasis is present
- Value no: no supraclavicular lymph node metastasis detected

FEATURE: axillar (metastasis to axillary lymph nodes - armpit area)
- Value yes: axillary lymph node metastasis is present
- Value no: no axillary lymph node metastasis detected
- Value ?: missing - axillary lymph node status was not assessed or recorded

FEATURE: mediastinum (metastasis to mediastinal lymph nodes - chest cavity)
- Value yes: mediastinal lymph node metastasis is present
- Value no: no mediastinal lymph node metastasis detected

FEATURE: abdominal (metastasis to abdominal lymph nodes)
- Value yes: abdominal lymph node metastasis is present
- Value no: no abdominal lymph node metastasis detected

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "age_<30", "sex_male", "bone_yes") and the value is the complete description string.

{
  "age_<30": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_30-59": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_>=60": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sex_male": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sex_female": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sex_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "histologic-type_epidermoid": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "histologic-type_adeno": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "histologic-type_anaplastic": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "histologic-type_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "degree-of-diffe_well": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "degree-of-diffe_fairly": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "degree-of-diffe_poorly": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "degree-of-diffe_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bone_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bone_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bone-marrow_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bone-marrow_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "lung_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "lung_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pleura_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pleura_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "peritoneum_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "peritoneum_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "liver_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "liver_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "brain_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "brain_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "skin_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "skin_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "skin_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "neck_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "neck_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "supraclavicular_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "supraclavicular_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "axillar_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "axillar_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "axillar_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mediastinum_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mediastinum_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "abdominal_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "abdominal_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 42 feature-value pairs listed above (including all "?" missing value entries).
```

---

## 8. Congressional Voting

------

### Prompt:

```
You are an expert in American political science, legislative behavior analysis, and congressional voting patterns during the Reagan era (1980s). Generate comprehensive descriptions for categorical feature values used in analyzing 1984 United States Congressional voting records.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this vote represents in the context of 1984 American politics.
[INDICATOR] 2-3 sentences: What this voting position indicates about the legislator's political stance or party alignment.
[PATTERN] 2-3 sentences: Typical voting patterns - which party members commonly took this position and why.
[DISTINCTION] 2-3 sentences: How this voting position differs from the other possible positions on this issue.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "United States" not "US", write "Democratic Party" not "Dems")
- NO obscure jargon - descriptions should be understandable to general readers
- Provide historical context for each legislative issue where helpful

Here are ALL the feature-value pairs that need descriptions:

FEATURE: handicapped-infants (vote on legislation regarding treatment of handicapped infants)
- Value y: voted yea (in favor of the bill)
- Value n: voted nay (against the bill)
- Value ?: did not vote or position unknown

FEATURE: water-project-cost-sharing (vote on water project cost sharing between federal and state governments)
- Value y: voted yea (in favor of cost sharing)
- Value n: voted nay (against cost sharing)
- Value ?: did not vote or position unknown

FEATURE: adoption-of-the-budget-resolution (vote on adopting the federal budget resolution)
- Value y: voted yea (in favor of the budget resolution)
- Value n: voted nay (against the budget resolution)
- Value ?: did not vote or position unknown

FEATURE: physician-fee-freeze (vote on freezing physician fees under Medicare)
- Value y: voted yea (in favor of the fee freeze)
- Value n: voted nay (against the fee freeze)
- Value ?: did not vote or position unknown

FEATURE: el-salvador-aid (vote on providing military/economic aid to El Salvador)
- Value y: voted yea (in favor of aid to El Salvador)
- Value n: voted nay (against aid to El Salvador)
- Value ?: did not vote or position unknown

FEATURE: religious-groups-in-schools (vote on allowing religious groups access to public schools)
- Value y: voted yea (in favor of religious groups in schools)
- Value n: voted nay (against religious groups in schools)
- Value ?: did not vote or position unknown

FEATURE: anti-satellite-test-ban (vote on banning anti-satellite weapon testing)
- Value y: voted yea (in favor of the test ban)
- Value n: voted nay (against the test ban)
- Value ?: did not vote or position unknown

FEATURE: aid-to-nicaraguan-contras (vote on providing aid to Nicaraguan Contra rebels)
- Value y: voted yea (in favor of aid to Contras)
- Value n: voted nay (against aid to Contras)
- Value ?: did not vote or position unknown

FEATURE: mx-missile (vote on the MX intercontinental ballistic missile program)
- Value y: voted yea (in favor of the MX missile program)
- Value n: voted nay (against the MX missile program)
- Value ?: did not vote or position unknown

FEATURE: immigration (vote on immigration reform legislation)
- Value y: voted yea (in favor of immigration reform)
- Value n: voted nay (against immigration reform)
- Value ?: did not vote or position unknown

FEATURE: synfuels-corporation-cutback (vote on cutting back the Synthetic Fuels Corporation)
- Value y: voted yea (in favor of cutting back synfuels corporation)
- Value n: voted nay (against cutting back synfuels corporation)
- Value ?: did not vote or position unknown

FEATURE: education-spending (vote on education spending legislation)
- Value y: voted yea (in favor of the education spending bill)
- Value n: voted nay (against the education spending bill)
- Value ?: did not vote or position unknown

FEATURE: superfund-right-to-sue (vote on right to sue provisions in the Superfund toxic waste cleanup program)
- Value y: voted yea (in favor of right to sue provisions)
- Value n: voted nay (against right to sue provisions)
- Value ?: did not vote or position unknown

FEATURE: crime (vote on crime legislation)
- Value y: voted yea (in favor of the crime bill)
- Value n: voted nay (against the crime bill)
- Value ?: did not vote or position unknown

FEATURE: duty-free-exports (vote on duty-free export legislation)
- Value y: voted yea (in favor of duty-free exports)
- Value n: voted nay (against duty-free exports)
- Value ?: did not vote or position unknown

FEATURE: export-administration-act-south-africa (vote on export restrictions related to South Africa under apartheid)
- Value y: voted yea (in favor of export restrictions on South Africa)
- Value n: voted nay (against export restrictions on South Africa)
- Value ?: did not vote or position unknown

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "handicapped-infants_y", "water-project-cost-sharing_n") and the value is the complete description string.

{
  "handicapped-infants_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "handicapped-infants_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "handicapped-infants_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "water-project-cost-sharing_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "water-project-cost-sharing_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "water-project-cost-sharing_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "adoption-of-the-budget-resolution_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "adoption-of-the-budget-resolution_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "adoption-of-the-budget-resolution_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "physician-fee-freeze_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "physician-fee-freeze_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "physician-fee-freeze_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "el-salvador-aid_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "el-salvador-aid_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "el-salvador-aid_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "religious-groups-in-schools_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "religious-groups-in-schools_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "religious-groups-in-schools_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "anti-satellite-test-ban_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "anti-satellite-test-ban_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "anti-satellite-test-ban_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "aid-to-nicaraguan-contras_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "aid-to-nicaraguan-contras_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "aid-to-nicaraguan-contras_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mx-missile_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mx-missile_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "mx-missile_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "immigration_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "immigration_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "immigration_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "synfuels-corporation-cutback_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "synfuels-corporation-cutback_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "synfuels-corporation-cutback_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education-spending_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education-spending_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education-spending_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "superfund-right-to-sue_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "superfund-right-to-sue_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "superfund-right-to-sue_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "crime_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "crime_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "crime_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "duty-free-exports_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "duty-free-exports_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "duty-free-exports_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "export-administration-act-south-africa_y": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "export-administration-act-south-africa_n": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "export-administration-act-south-africa_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 48 feature-value pairs listed above.
```

---

## 9. SPECT Heart

### Prompt:

```
You are an expert in nuclear cardiology, cardiac imaging diagnostics, and medical image analysis. Generate comprehensive descriptions for binary feature values used in a cardiac Single Proton Emission Computed Tomography image classification task. This dataset contains processed features extracted from SPECT heart images to diagnose whether patients have normal or abnormal cardiac conditions.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of cardiac SPECT imaging diagnostics.
[INDICATOR] 2-3 sentences: What this value indicates about potential cardiac abnormalities or heart health status.
[PATTERN] 2-3 sentences: Typical clinical patterns or diagnostic scenarios where this value commonly appears.
[DISTINCTION] 2-3 sentences: How this value differs from the other possible value for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "Single Proton Emission Computed Tomography" not "SPECT")
- NO obscure jargon - descriptions should be understandable to medical students and general healthcare readers
- Reference concepts like myocardial perfusion, blood flow, heart wall segments, and diagnostic thresholds where helpful
- Consider how these binary features contribute to the overall cardiac diagnosis

Here are ALL the feature-value pairs that need descriptions:

=== TARGET CLASS (Overall Diagnosis) ===

FEATURE: OVERALL_DIAGNOSIS (final cardiac diagnosis)
- Value 0: normal cardiac condition - no significant abnormalities detected
- Value 1: abnormal cardiac condition - significant abnormalities detected

=== PARTIAL DIAGNOSTIC FEATURES (F1-F22) ===
Note: Each feature represents a binary indicator derived from processed SPECT image data, reflecting whether a specific regional or functional cardiac measurement exceeds a diagnostic threshold.

FEATURE: F1 (partial diagnosis 1 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F2 (partial diagnosis 2 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F3 (partial diagnosis 3 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F4 (partial diagnosis 4 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F5 (partial diagnosis 5 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F6 (partial diagnosis 6 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F7 (partial diagnosis 7 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F8 (partial diagnosis 8 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F9 (partial diagnosis 9 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F10 (partial diagnosis 10 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F11 (partial diagnosis 11 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F12 (partial diagnosis 12 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F13 (partial diagnosis 13 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F14 (partial diagnosis 14 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F15 (partial diagnosis 15 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F16 (partial diagnosis 16 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F17 (partial diagnosis 17 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F18 (partial diagnosis 18 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F19 (partial diagnosis 19 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F20 (partial diagnosis 20 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F21 (partial diagnosis 21 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

FEATURE: F22 (partial diagnosis 22 - regional perfusion indicator)
- Value 0: measurement below threshold - no abnormality indicated in this region/parameter
- Value 1: measurement above threshold - potential abnormality indicated in this region/parameter

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "OVERALL_DIAGNOSIS_0", "F1_0", "F15_1") and the value is the complete description string.

{
  "OVERALL_DIAGNOSIS_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "OVERALL_DIAGNOSIS_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F1_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F1_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F2_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F2_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F3_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F3_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F4_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F4_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F5_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F5_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F6_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F6_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F7_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F7_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F8_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F8_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F9_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F9_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F10_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F10_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F11_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F11_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F12_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F12_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F13_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F13_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F14_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F14_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F15_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F15_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F16_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F16_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F17_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F17_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F18_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F18_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F19_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F19_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F20_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F20_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F21_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F21_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F22_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "F22_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 46 feature-value pairs listed above.
```

---

## 10. Lenses

### Prompt:

```
You are an expert in optometry, contact lens fitting, and ophthalmic clinical decision-making. Generate comprehensive descriptions for categorical feature values used in a contact lens prescription decision task. This dataset helps determine whether patients should be fitted with hard contact lenses, soft contact lenses, or should not wear contact lenses at all, based on their ocular and physiological characteristics.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of contact lens fitting assessment.
[INDICATOR] 2-3 sentences: What this value indicates about suitability for different types of contact lenses.
[PATTERN] 2-3 sentences: Typical clinical patterns or fitting scenarios where this value plays a significant role.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "presbyopia" not "presbyopic Rx")
- NO obscure jargon - descriptions should be understandable to optometry students and general readers
- Reference concepts like tear film quality, corneal shape, refractive error, and lens material properties where helpful
- Consider how these factors interact to determine appropriate lens type

Here are ALL the feature-value pairs that need descriptions:

=== TARGET CLASS (Lens Recommendation) ===

FEATURE: lens_type (recommended contact lens type)
- Value 1: hard contact lenses recommended - rigid gas permeable lenses
- Value 2: soft contact lenses recommended - flexible hydrogel lenses
- Value 3: no contact lenses recommended - patient not suitable for contact lens wear

=== PATIENT AGE CATEGORY ===

FEATURE: age (patient's age category related to presbyopia status)
- Value young: young patient - typically under 40, no presbyopia, full accommodation ability
- Value pre-presbyopic: pre-presbyopic patient - typically 40-45, early accommodation decline
- Value presbyopic: presbyopic patient - typically over 45, significant accommodation loss, needs reading correction

=== SPECTACLE PRESCRIPTION TYPE ===

FEATURE: spectacle_prescription (type of refractive error)
- Value myope: myopic patient - nearsighted, can see near objects clearly but distant objects are blurry
- Value hypermetrope: hypermetropic patient - farsighted, distant objects may be clearer than near objects

=== ASTIGMATISM STATUS ===

FEATURE: astigmatic (presence of astigmatism)
- Value no: no astigmatism - cornea has regular spherical curvature
- Value yes: astigmatism present - cornea has irregular or toric curvature requiring correction

=== TEAR PRODUCTION ===

FEATURE: tear_production_rate (patient's tear film production level)
- Value reduced: reduced tear production - insufficient tears for comfortable contact lens wear
- Value normal: normal tear production - adequate tears to support contact lens wear

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "lens_type_1", "age_young", "tear_production_rate_reduced") and the value is the complete description string.

{
  "lens_type_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "lens_type_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "lens_type_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_young": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_pre-presbyopic": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_presbyopic": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spectacle_prescription_myope": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "spectacle_prescription_hypermetrope": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "astigmatic_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "astigmatic_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tear_production_rate_reduced": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tear_production_rate_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 12 feature-value pairs listed above.
```

---

## 11. Splice

### Prompt:

```
You are an expert in molecular biology, genomics, and bioinformatics specializing in gene structure and messenger ribonucleic acid splicing mechanisms. Generate comprehensive descriptions for categorical feature values used in a deoxyribonucleic acid splice junction recognition task. This dataset contains primate gene sequences where the goal is to identify boundaries between exons (protein-coding regions retained after splicing) and introns (non-coding regions removed during splicing).

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of deoxyribonucleic acid sequence analysis and splice site recognition.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of different splice junction types at this position.
[PATTERN] 2-3 sentences: Typical sequence patterns or biological contexts where this nucleotide commonly appears at this position.
[DISTINCTION] 2-3 sentences: How this value differs from other possible nucleotide values at this position.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "deoxyribonucleic acid" not "DNA", "messenger ribonucleic acid" not "mRNA")
- NO obscure jargon - descriptions should be understandable to biology students and general readers
- Reference concepts like consensus sequences, base pairing, purine/pyrimidine classification, and splice site motifs where helpful
- Consider how nucleotide identity at each position contributes to splice site recognition

BIOLOGICAL CONTEXT:
- Exon-Intron (EI) boundaries typically have consensus "GT" at positions +1,+2 (donor site)
- Intron-Exon (IE) boundaries typically have consensus "AG" at positions -2,-1 (acceptor site)
- Surrounding sequence context helps distinguish true splice sites from similar sequences

Here are ALL the feature-value pairs that need descriptions:

=== TARGET CLASS (Splice Junction Type) ===

FEATURE: class (type of splice junction)
- Value EI: exon-to-intron boundary (donor site) - marks where coding sequence ends and non-coding intron begins
- Value IE: intron-to-exon boundary (acceptor site) - marks where non-coding intron ends and coding sequence resumes
- Value N: neither - not a splice junction, sequence does not contain a splicing boundary

=== NUCLEOTIDE VALUES (for all 60 sequence positions) ===

FEATURE: nucleotide (base at any sequence position from -30 to +30)
- Value A: adenine - a purine base that pairs with thymine
- Value G: guanine - a purine base that pairs with cytosine
- Value T: thymine - a pyrimidine base that pairs with adenine
- Value C: cytosine - a pyrimidine base that pairs with guanine
- Value D: ambiguous - represents adenine, guanine, or thymine (not cytosine)
- Value N: ambiguous - represents any of the four standard nucleotides
- Value S: ambiguous - represents cytosine or guanine (strong bases)
- Value R: ambiguous - represents adenine or guanine (purines)

=== POSITION-SPECIFIC CONTEXT (Key positions for splice recognition) ===

FEATURE: position_minus2 (nucleotide at position -2, critical for acceptor sites)
- Value A: adenine at position -2 - strongly associated with intron-exon acceptor sites (AG consensus)
- Value G: guanine at position -2 - less common at acceptor sites
- Value T: thymine at position -2 - less common at acceptor sites
- Value C: cytosine at position -2 - less common at acceptor sites

FEATURE: position_minus1 (nucleotide at position -1, critical for acceptor sites)
- Value A: adenine at position -1 - less common at acceptor sites
- Value G: guanine at position -1 - strongly associated with intron-exon acceptor sites (AG consensus)
- Value T: thymine at position -1 - less common at acceptor sites
- Value C: cytosine at position -1 - less common at acceptor sites

FEATURE: position_plus1 (nucleotide at position +1, critical for donor sites)
- Value A: adenine at position +1 - less common at donor sites
- Value G: guanine at position +1 - strongly associated with exon-intron donor sites (GT consensus)
- Value T: thymine at position +1 - less common at donor sites
- Value C: cytosine at position +1 - less common at donor sites

FEATURE: position_plus2 (nucleotide at position +2, critical for donor sites)
- Value A: adenine at position +2 - less common at donor sites
- Value G: guanine at position +2 - less common at donor sites
- Value T: thymine at position +2 - strongly associated with exon-intron donor sites (GT consensus)
- Value C: cytosine at position +2 - less common at donor sites

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "class_EI", "nucleotide_A", "position_minus1_G") and the value is the complete description string.

{
  "class_EI": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "class_IE": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "class_N": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "nucleotide_A": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "nucleotide_G": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "nucleotide_T": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "nucleotide_C": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "nucleotide_D": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "nucleotide_N": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "nucleotide_S": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "nucleotide_R": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_minus2_A": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_minus2_G": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_minus2_T": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_minus2_C": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_minus1_A": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_minus1_G": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_minus1_T": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_minus1_C": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_plus1_A": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_plus1_G": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_plus1_T": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_plus1_C": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_plus2_A": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_plus2_G": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_plus2_T": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "position_plus2_C": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 27 feature-value pairs listed above.
```

---

## 12. Teaching Assistant

------

### Prompt:

```
You are an expert in higher education assessment, teaching effectiveness evaluation, and educational psychology specializing in graduate teaching assistant performance. Generate comprehensive descriptions for categorical feature values used in a teaching assistant evaluation prediction task. This dataset helps predict whether a teaching assistant will receive low, medium, or high teaching performance ratings based on various factors including language background, course characteristics, and class context.
For EACH feature-value pair below, generate a description following this EXACT format:
[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of teaching assistant evaluation.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of different teaching performance outcomes.
[PATTERN] 2-3 sentences: Typical patterns or scenarios where this value commonly appears and its relationship to teaching effectiveness.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.
⚠️ IMPORTANT:

Use CONCRETE, STRAIGHTFORWARD descriptions
NO abbreviations or acronyms (write "teaching assistant" not "TA")
NO obscure jargon - descriptions should be understandable to education administrators and general readers
Reference concepts like student-instructor interaction, language proficiency, class management, course difficulty, and teaching workload where helpful
Consider how these factors interact to influence teaching performance evaluations
For instructor and course identifiers, since the exact identity is anonymized, describe the ROLE of having a specific instructor/course assignment and how variation across instructors/courses affects teaching evaluations

EDUCATIONAL CONTEXT:

Teaching assistants in statistics departments often lead discussion sections, grade assignments, and hold office hours
Non-native English speakers may face additional communication challenges but often bring diverse perspectives
Summer semesters are typically more intensive with compressed schedules
Larger classes present different challenges than smaller ones (less individual attention vs. more anonymity)
Course difficulty and instructor expectations significantly influence teaching assistant workload and evaluation standards
There are 25 different instructors, each with unique teaching philosophies, grading standards, and expectations for their teaching assistants
There are 26 different statistics courses, each with different difficulty levels, student populations, and content areas

Here are ALL the feature-value pairs that need descriptions:
=== NATIVE ENGLISH SPEAKER STATUS ===
FEATURE: native_english (whether the teaching assistant is a native English speaker)

Value 1: native English speaker - teaching assistant's first language is English
Value 2: non-native English speaker - teaching assistant's first language is not English (international student)

=== COURSE INSTRUCTOR (25 unique instructors) ===
FEATURE: instructor (the faculty member supervising the course, anonymized as numeric identifier)

Value 1: instructor number 1 - one of the 25 faculty members supervising a statistics course
Value 2: instructor number 2 - one of the 25 faculty members supervising a statistics course
Value 3: instructor number 3 - one of the 25 faculty members supervising a statistics course
Value 4: instructor number 4 - one of the 25 faculty members supervising a statistics course
Value 5: instructor number 5 - one of the 25 faculty members supervising a statistics course
Value 6: instructor number 6 - one of the 25 faculty members supervising a statistics course
Value 7: instructor number 7 - one of the 25 faculty members supervising a statistics course
Value 8: instructor number 8 - one of the 25 faculty members supervising a statistics course
Value 9: instructor number 9 - one of the 25 faculty members supervising a statistics course
Value 10: instructor number 10 - one of the 25 faculty members supervising a statistics course
Value 11: instructor number 11 - one of the 25 faculty members supervising a statistics course
Value 12: instructor number 12 - one of the 25 faculty members supervising a statistics course
Value 13: instructor number 13 - one of the 25 faculty members supervising a statistics course
Value 14: instructor number 14 - one of the 25 faculty members supervising a statistics course
Value 15: instructor number 15 - one of the 25 faculty members supervising a statistics course
Value 16: instructor number 16 - one of the 25 faculty members supervising a statistics course
Value 17: instructor number 17 - one of the 25 faculty members supervising a statistics course
Value 18: instructor number 18 - one of the 25 faculty members supervising a statistics course
Value 19: instructor number 19 - one of the 25 faculty members supervising a statistics course
Value 20: instructor number 20 - one of the 25 faculty members supervising a statistics course
Value 21: instructor number 21 - one of the 25 faculty members supervising a statistics course
Value 22: instructor number 22 - one of the 25 faculty members supervising a statistics course
Value 23: instructor number 23 - one of the 25 faculty members supervising a statistics course
Value 24: instructor number 24 - one of the 25 faculty members supervising a statistics course
Value 25: instructor number 25 - one of the 25 faculty members supervising a statistics course

=== COURSE (26 unique courses) ===
FEATURE: course (the specific statistics course, anonymized as numeric identifier)

Value 1: statistics course number 1 - one of the 26 different statistics courses offered
Value 2: statistics course number 2 - one of the 26 different statistics courses offered
Value 3: statistics course number 3 - one of the 26 different statistics courses offered
Value 4: statistics course number 4 - one of the 26 different statistics courses offered
Value 5: statistics course number 5 - one of the 26 different statistics courses offered
Value 6: statistics course number 6 - one of the 26 different statistics courses offered
Value 7: statistics course number 7 - one of the 26 different statistics courses offered
Value 8: statistics course number 8 - one of the 26 different statistics courses offered
Value 9: statistics course number 9 - one of the 26 different statistics courses offered
Value 10: statistics course number 10 - one of the 26 different statistics courses offered
Value 11: statistics course number 11 - one of the 26 different statistics courses offered
Value 12: statistics course number 12 - one of the 26 different statistics courses offered
Value 13: statistics course number 13 - one of the 26 different statistics courses offered
Value 14: statistics course number 14 - one of the 26 different statistics courses offered
Value 15: statistics course number 15 - one of the 26 different statistics courses offered
Value 16: statistics course number 16 - one of the 26 different statistics courses offered
Value 17: statistics course number 17 - one of the 26 different statistics courses offered
Value 18: statistics course number 18 - one of the 26 different statistics courses offered
Value 19: statistics course number 19 - one of the 26 different statistics courses offered
Value 20: statistics course number 20 - one of the 26 different statistics courses offered
Value 21: statistics course number 21 - one of the 26 different statistics courses offered
Value 22: statistics course number 22 - one of the 26 different statistics courses offered
Value 23: statistics course number 23 - one of the 26 different statistics courses offered
Value 24: statistics course number 24 - one of the 26 different statistics courses offered
Value 25: statistics course number 25 - one of the 26 different statistics courses offered
Value 26: statistics course number 26 - one of the 26 different statistics courses offered

=== SEMESTER TYPE ===
FEATURE: semester (type of academic semester)

Value 1: summer semester - intensive summer session with compressed schedule
Value 2: regular semester - standard fall or spring semester with normal pace

=== CLASS SIZE (discretized into categories) ===
FEATURE: class_size (number of students in the class, discretized)

Value small: small class size - fewer than 20 students, enables high individual attention and personalized interaction
Value medium: medium class size - between 20 and 40 students, balanced interaction opportunities
Value large: large class size - more than 40 students, limited individual attention and greater management demands

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "native_english_1", "instructor_14", "course_7", "class_size_small") and the value is the complete description string.
⚠️ CRITICAL: You MUST generate a SEPARATE description entry for EVERY individual value listed above. Do NOT use generic placeholders like "instructor_categorical" or "course_categorical". Each instructor (1-25) and each course (1-26) must have its own unique key and description entry.
{
"native_english_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"native_english_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_6": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_7": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_8": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_10": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_11": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_12": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_13": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_14": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_15": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_16": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_17": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_18": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_19": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_20": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_21": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_22": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_23": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_24": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"instructor_25": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_6": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_7": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_8": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_10": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_11": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_12": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_13": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_14": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_15": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_16": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_17": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_18": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_19": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_20": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_21": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_22": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_23": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_24": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_25": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"course_26": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"semester_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"semester_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"class_size_small": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"class_size_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"class_size_large": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}
Generate descriptions for ALL 58 feature-value pairs listed above. Every single key shown in the JSON template must appear in your output.
```

---

## 13. Amphibians


### Prompt:

```
You are an expert in herpetology, conservation biology, and ecological assessment specializing in amphibian habitat evaluation and species distribution modeling. Generate comprehensive descriptions for categorical feature values used in predicting the presence of amphibian species near water reservoirs in Poland. This dataset was derived from Geographic Information Systems, satellite images, and natural inventories prepared for Environmental Impact Assessment reports for two planned road projects (A1 motorway and S52 expressway) in Poland. The goal is to predict which amphibian species are present based on habitat characteristics.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of amphibian habitat assessment.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of amphibian presence or habitat suitability.
[PATTERN] 2-3 sentences: Typical ecological patterns or environmental contexts where this value commonly occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "Geographic Information Systems" not "GIS")
- NO obscure jargon - descriptions should be understandable to ecology students and environmental planners
- Reference concepts like habitat suitability, breeding requirements, anthropogenic disturbance, and species-specific preferences where helpful
- Consider how these environmental factors relate to amphibian survival and reproduction

ECOLOGICAL CONTEXT FOR AMPHIBIAN HABITAT ASSESSMENT:
- Amphibians require aquatic habitats for breeding and terrestrial habitats for foraging and overwintering
- Water quality, vegetation cover, and connectivity to terrestrial habitats are critical factors
- Human disturbance (roads, buildings, fishing, pollution) negatively affects amphibian populations
- Different species have varying habitat preferences and tolerance to disturbance
- Amphibians are sensitive bioindicators of environmental health
- The seven target species are: Green frogs, Brown frogs, Common toad, Fire-bellied toad, Tree frog, Common newt, and Great crested newt

Here are ALL the feature-value pairs that need descriptions:

=== TARGET LABELS (Amphibian Species Presence) ===

FEATURE: green_frogs (presence of Green frogs - Pelophylax species complex)
- Value 0: absent - Green frogs were not observed at this water reservoir
- Value 1: present - Green frogs were observed at this water reservoir

FEATURE: brown_frogs (presence of Brown frogs - Rana temporaria and related species)
- Value 0: absent - Brown frogs were not observed at this water reservoir
- Value 1: present - Brown frogs were observed at this water reservoir

FEATURE: common_toad (presence of Common toad - Bufo bufo)
- Value 0: absent - Common toad was not observed at this water reservoir
- Value 1: present - Common toad was observed at this water reservoir

FEATURE: fire_bellied_toad (presence of Fire-bellied toad - Bombina bombina)
- Value 0: absent - Fire-bellied toad was not observed at this water reservoir
- Value 1: present - Fire-bellied toad was observed at this water reservoir

FEATURE: tree_frog (presence of European Tree frog - Hyla arborea)
- Value 0: absent - Tree frog was not observed at this water reservoir
- Value 1: present - Tree frog was observed at this water reservoir

FEATURE: common_newt (presence of Common newt - Lissotriton vulgaris)
- Value 0: absent - Common newt was not observed at this water reservoir
- Value 1: present - Common newt was observed at this water reservoir

FEATURE: great_crested_newt (presence of Great crested newt - Triturus cristatus)
- Value 0: absent - Great crested newt was not observed at this water reservoir
- Value 1: present - Great crested newt was observed at this water reservoir

=== LOCATION FEATURE ===

FEATURE: motorway (road project location identifier)
- Value A1: A1 motorway section - water reservoir located along the planned A1 motorway in northern Silesian Voivodeship, approximately 75 kilometers long
- Value S52: S52 expressway section - water reservoir located along the planned Beskidy Integration Way (S52 expressway) between Bielsko Biala and Glogoczow, approximately 60 kilometers long

=== WATER RESERVOIR PHYSICAL FEATURES (Numerical - Binned) ===

FEATURE: SR (surface area of water reservoir in square meters, range 30-500000)
- Value very_small: very small reservoir (less than 500 square meters) - small ponds and puddles
- Value small: small reservoir (500-2000 square meters) - typical small ponds
- Value medium: medium reservoir (2000-10000 square meters) - moderate-sized ponds and small lakes
- Value large: large reservoir (10000-50000 square meters) - large ponds and lakes
- Value very_large: very large reservoir (greater than 50000 square meters) - major water bodies

FEATURE: NR (number of water reservoirs in the habitat, range 1-12)
- Value single: single reservoir (1) - only one water body in the habitat
- Value few: few reservoirs (2-3) - a small cluster of water bodies
- Value multiple: multiple reservoirs (4 or more) - many water bodies in the habitat area

=== WATER RESERVOIR TYPE ===

FEATURE: TR (type of water reservoir)
- Value 1: natural feature reservoirs - natural or anthropogenic water reservoirs with natural characteristics, including post-exploitation subsidence reservoirs, not subjected to naturalization
- Value 2: recently formed reservoirs - newly created water bodies not yet subjected to naturalization processes
- Value 5: settling ponds - water reservoirs designed for sediment settling, often associated with industrial or agricultural activities
- Value 7: reservoirs near houses - water bodies located in close proximity to residential buildings
- Value 11: technological reservoirs - water bodies created for or used in technological and industrial processes
- Value 12: allotment garden reservoirs - water bodies located within allotment gardens and community garden areas
- Value 14: trenches and ditches - linear water-filled channels and drainage structures
- Value 15: wet meadows and marshes - wet meadows, flood plains, and marshy areas with standing or slow-moving water

=== VEGETATION FEATURES ===

FEATURE: VR (presence and extent of vegetation within the reservoir)
- Value 0: no vegetation - water reservoir has no aquatic or emergent vegetation
- Value 1: narrow edge patches - vegetation present only in narrow patches along the reservoir edges
- Value 2: heavily overgrown areas - reservoir has areas that are heavily overgrown with vegetation
- Value 3: lush with open areas - lush vegetation within the reservoir with some portions remaining devoid of vegetation
- Value 4: completely overgrown - reservoir completely overgrown with vegetation and disappearing water table

=== SURROUNDING LAND COVER FEATURES ===

FEATURE: SUR1 (dominant surrounding land cover - the most prevalent type of land cover surrounding the water reservoir)
- Value 1: forest and woodland - forest areas with meadows and densely wooded areas
- Value 2: wasteland and meadows - areas of wasteland, abandoned land, and natural meadows
- Value 4: parks and green areas - managed parks, recreational green spaces, and urban green areas
- Value 6: dispersed habitation - dispersed residential development with orchards and gardens
- Value 7: river valleys - natural river valley landscapes and riparian zones
- Value 9: roads and streets - areas dominated by transportation infrastructure including roads and streets
- Value 10: agricultural land - cultivated agricultural fields and farmland
- Value 14: trenches - areas characterized by drainage trenches and channels

FEATURE: SUR2 (secondary surrounding land cover - the second most dominant type of land cover surrounding the water reservoir)
- Value 1: forest and woodland - forest areas with meadows and densely wooded areas
- Value 2: wasteland and meadows - areas of wasteland, abandoned land, and natural meadows
- Value 6: dispersed habitation - dispersed residential development with orchards and gardens
- Value 7: river valleys - natural river valley landscapes and riparian zones
- Value 9: roads and streets - areas dominated by transportation infrastructure
- Value 10: agricultural land - cultivated agricultural fields and farmland
- Value 11: technological areas - industrial and technological land use areas

FEATURE: SUR3 (tertiary surrounding land cover - the third most dominant type of land cover surrounding the water reservoir)
- Value 1: forest and woodland - forest areas with meadows and densely wooded areas
- Value 2: wasteland and meadows - areas of wasteland, abandoned land, and natural meadows
- Value 5: dense development - dense building development and industrial areas
- Value 6: dispersed habitation - dispersed residential development with orchards and gardens
- Value 7: river valleys - natural river valley landscapes and riparian zones
- Value 9: roads and streets - areas dominated by transportation infrastructure
- Value 10: agricultural land - cultivated agricultural fields and farmland
- Value 11: technological areas - industrial and technological land use areas

=== HUMAN USE AND DISTURBANCE FEATURES ===

FEATURE: UR (human use of water reservoir)
- Value 0: unused by humans - reservoir is not used by humans, making it very attractive for amphibians
- Value 1: recreational and scenic use - reservoir used for recreation and scenic purposes with maintenance work performed
- Value 3: economic use - reservoir used economically, often for fish farming activities

FEATURE: FR (presence and intensity of fishing activity)
- Value 0: no or occasional fishing - lack of fishing activity or only occasional, minimal fishing
- Value 1: intense fishing - reservoir subject to intense fishing pressure
- Value 2: breeding reservoir - reservoir used specifically for fish breeding purposes
- Value 3: moderate fishing pressure - moderate level of fishing activity
- Value 4: high fishing and breeding - high intensity of both fishing and fish breeding activities

FEATURE: MR (maintenance status and cleanliness of the reservoir)
- Value 0: clean - reservoir is clean with no significant litter or debris
- Value 1: slightly littered - reservoir has slight amounts of litter and minor pollution
- Value 2: heavily littered - reservoir is heavily or very heavily littered with trash and debris

FEATURE: CR (type of shoreline construction)
- Value 1: natural shore - reservoir has natural, unmodified shoreline
- Value 2: concrete shore - reservoir has artificial concrete shoreline construction

=== ACCESS AND DISTANCE FEATURES ===

FEATURE: OR (percentage of reservoir edge with access to undeveloped terrestrial habitat, range 25-100)
- Value low_access: low access (25-50 percent) - limited connectivity between water and undeveloped terrestrial habitat
- Value medium_access: medium access (50-75 percent) - moderate connectivity to terrestrial amphibian habitat
- Value high_access: high access (75-100 percent) - extensive connectivity with terrestrial habitat along most of the shoreline

FEATURE: RR (minimum distance from water reservoir to roads - ordinal scale)
- Value 0: very close to road (less than 50 meters) - reservoir in immediate proximity to road infrastructure
- Value 1: close to road (50-100 meters) - reservoir relatively close to roads
- Value 2: moderate distance (100-200 meters) - reservoir at moderate distance from roads
- Value 5: far from road (200-500 meters) - reservoir at considerable distance from roads
- Value 9: very far from road (500-1000 meters) - reservoir well separated from road infrastructure
- Value 10: extremely far from road (greater than 1000 meters) - reservoir very isolated from roads

FEATURE: BR (minimum distance from water reservoir to buildings - ordinal scale)
- Value 0: very close to buildings (less than 50 meters) - reservoir in immediate proximity to built structures
- Value 1: close to buildings (50-100 meters) - reservoir relatively close to buildings
- Value 2: moderate distance (100-200 meters) - reservoir at moderate distance from buildings
- Value 5: far from buildings (200-500 meters) - reservoir at considerable distance from built areas
- Value 9: very far from buildings (500-1000 meters) - reservoir well separated from development
- Value 10: extremely far from buildings (greater than 1000 meters) - reservoir very isolated from human habitation

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "green_frogs_0", "TR_1", "VR_0") and the value is the complete description string.

{
  "green_frogs_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "green_frogs_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "brown_frogs_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "brown_frogs_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "common_toad_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "common_toad_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fire_bellied_toad_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fire_bellied_toad_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tree_frog_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "tree_frog_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "common_newt_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "common_newt_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "great_crested_newt_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "great_crested_newt_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "motorway_A1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "motorway_S52": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SR_very_small": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SR_small": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SR_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SR_large": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SR_very_large": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NR_single": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NR_few": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NR_multiple": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TR_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TR_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TR_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TR_7": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TR_11": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TR_12": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TR_14": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TR_15": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "VR_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "VR_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "VR_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "VR_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "VR_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR1_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR1_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR1_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR1_6": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR1_7": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR1_9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR1_10": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR1_14": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR2_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR2_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR2_6": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR2_7": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR2_9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR2_10": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR2_11": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR3_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR3_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR3_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR3_6": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR3_7": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR3_9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR3_10": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SUR3_11": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "UR_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "UR_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "UR_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FR_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FR_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FR_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FR_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FR_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "MR_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "MR_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "MR_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CR_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CR_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "OR_low_access": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "OR_medium_access": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "OR_high_access": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "RR_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "RR_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "RR_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "RR_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "RR_9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "RR_10": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "BR_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "BR_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "BR_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "BR_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "BR_9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "BR_10": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 85 feature-value pairs listed above.
```

---

## 14. Auction Verification


### Prompt:

```
You are an expert in process modeling, formal verification, and auction theory specializing in simultaneous multi-round auctions used for spectrum allocation. Generate comprehensive descriptions for categorical feature values used in predicting whether certain auction outcomes are possible. This dataset models a simultaneous multi-round auction using Business Process Model and Notation, transforms these models to Petri nets, and uses model checking to verify whether specific outcomes are achievable given bidder capacities and product configurations.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of auction verification.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of verification success or auction outcome feasibility.
[PATTERN] 2-3 sentences: Typical verification scenarios or auction configurations where this value commonly occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "Business Process Model and Notation" not "BPMN")
- NO obscure jargon - descriptions should be understandable to computer science students and auction system designers
- Reference concepts like bidder capacity constraints, price feasibility, winner determination, and verification complexity where helpful
- Consider how these auction parameters relate to verification outcomes

TECHNICAL CONTEXT FOR AUCTION VERIFICATION:
- Simultaneous multi-round auctions are used for allocating valuable resources like radio frequency spectra
- Each bidder has a capacity limit determining the maximum number of products they can win
- Verification checks whether a specific price is achievable for a given product
- For some instances, verification also checks whether a specific bidder can win a product at a given price
- The verification result indicates whether the specified auction outcome is theoretically possible
- Verification time reflects the computational complexity of checking the outcome feasibility
- Four bidders compete for six products with varying capacity constraints

Here are ALL the feature-value pairs that need descriptions:

=== TARGET VARIABLES ===

FEATURE: verification_result (binary verification outcome - is the verified auction outcome possible?)
- Value False: not possible - the specified auction outcome (price and optionally winner) is not achievable under the given constraints
- Value True: possible - the specified auction outcome (price and optionally winner) is achievable under the given constraints

=== BIDDER CAPACITY FEATURES ===

FEATURE: process_b1_capacity (maximum number of products Bidder 1 can win)
- Value 0: zero capacity - Bidder 1 cannot win any products in this auction configuration
- Value 1: single capacity - Bidder 1 can win at most one product
- Value 2: double capacity - Bidder 1 can win at most two products

FEATURE: process_b2_capacity (maximum number of products Bidder 2 can win)
- Value 0: zero capacity - Bidder 2 cannot win any products in this auction configuration
- Value 1: single capacity - Bidder 2 can win at most one product
- Value 2: double capacity - Bidder 2 can win at most two products
- Value 3: triple capacity - Bidder 2 can win at most three products

FEATURE: process_b3_capacity (maximum number of products Bidder 3 can win)
- Value 1: single capacity - Bidder 3 can win at most one product
- Value 2: double capacity - Bidder 3 can win at most two products

FEATURE: process_b4_capacity (maximum number of products Bidder 4 can win)
- Value 0: zero capacity - Bidder 4 cannot win any products in this auction configuration
- Value 1: single capacity - Bidder 4 can win at most one product

=== PROPERTY VERIFICATION FEATURES ===

FEATURE: property_product (the specific product being verified in this auction instance)
- Value 1: Product 1 - verification is being performed for the first product in the auction
- Value 2: Product 2 - verification is being performed for the second product in the auction
- Value 3: Product 3 - verification is being performed for the third product in the auction
- Value 4: Product 4 - verification is being performed for the fourth product in the auction
- Value 5: Product 5 - verification is being performed for the fifth product in the auction
- Value 6: Product 6 - verification is being performed for the sixth product in the auction

FEATURE: property_winner (the specific bidder being verified as potential winner, 0 means only price is verified)
- Value 0: price only verification - verification checks only whether the price is achievable, without specifying a winner
- Value 1: Bidder 1 as winner - verification checks whether Bidder 1 can win the product at the specified price
- Value 2: Bidder 2 as winner - verification checks whether Bidder 2 can win the product at the specified price
- Value 3: Bidder 3 as winner - verification checks whether Bidder 3 can win the product at the specified price
- Value 4: Bidder 4 as winner - verification checks whether Bidder 4 can win the product at the specified price

=== NUMERICAL FEATURES (Binned) ===

FEATURE: property_price (the price level being verified, range 59-90)
- Value low: low price range (59-64) - verification is checking a relatively low price level
- Value medium_low: medium-low price range (65-69) - verification is checking a below-average price level
- Value medium: medium price range (70-74) - verification is checking a moderate price level
- Value medium_high: medium-high price range (75-79) - verification is checking an above-average price level
- Value high: high price range (80-90) - verification is checking a relatively high price level

FEATURE: verification_time (runtime of the verification procedure in time units, range approximately 77-41602)
- Value very_fast: very fast verification (less than 200 time units) - verification completed very quickly
- Value fast: fast verification (200-500 time units) - verification completed relatively quickly
- Value moderate: moderate verification time (500-2000 time units) - verification took a moderate amount of time
- Value slow: slow verification (2000-10000 time units) - verification took considerable time
- Value very_slow: very slow verification (greater than 10000 time units) - verification required extensive computation time

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "verification_result_True", "process_b1_capacity_0") and the value is the complete description string.

{
  "verification_result_False": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "verification_result_True": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b1_capacity_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b1_capacity_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b1_capacity_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b2_capacity_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b2_capacity_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b2_capacity_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b2_capacity_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b3_capacity_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b3_capacity_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b4_capacity_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "process_b4_capacity_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_product_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_product_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_product_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_product_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_product_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_product_6": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_winner_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_winner_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_winner_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_winner_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_winner_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_price_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_price_medium_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_price_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_price_medium_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "property_price_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "verification_time_very_fast": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "verification_time_fast": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "verification_time_moderate": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "verification_time_slow": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "verification_time_very_slow": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 35 feature-value pairs listed above.
```

---

## 15. Obesity Levels


### Prompt:

```
You are an expert in nutrition science, public health, and epidemiology specializing in obesity prevention and weight management. Generate comprehensive descriptions for categorical feature values used in predicting obesity levels based on eating habits and physical condition. This dataset includes data for estimating obesity levels in individuals from Mexico, Peru, and Colombia, collected through web surveys and augmented with synthetic data generation techniques.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of obesity assessment.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of obesity or weight-related health outcomes.
[PATTERN] 2-3 sentences: Typical lifestyle or demographic patterns where this value commonly occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "Body Mass Index" not "BMI")
- NO obscure jargon - descriptions should be understandable to health-conscious individuals and public health students
- Reference concepts like caloric balance, metabolic health, sedentary behavior, and nutritional quality where helpful
- Consider how these lifestyle factors relate to weight management and obesity risk

PUBLIC HEALTH CONTEXT FOR OBESITY ASSESSMENT:
- Obesity is defined as excessive fat accumulation that presents health risks, typically measured using Body Mass Index
- Body Mass Index categories: Insufficient Weight (below 18.5), Normal Weight (18.5-24.9), Overweight Level I (25.0-27.4), Overweight Level II (27.5-29.9), Obesity Type I (30.0-34.9), Obesity Type II (35.0-39.9), Obesity Type III (40.0 and above)
- Eating habits including meal frequency, vegetable consumption, and high-calorie food intake directly affect energy balance
- Physical activity and sedentary behaviors significantly influence caloric expenditure and metabolic health
- Family history of overweight suggests genetic predisposition and shared environmental factors
- Transportation choices reflect daily physical activity levels incorporated into routine activities
- The dataset includes individuals aged 14-61 years from Latin American countries

Here are ALL the feature-value pairs that need descriptions:

=== TARGET VARIABLE (Obesity Level Classification) ===

FEATURE: NObeyesdad (obesity level based on Body Mass Index calculation)
- Value Insufficient_Weight: Body Mass Index below 18.5 - individual is classified as underweight
- Value Normal_Weight: Body Mass Index between 18.5 and 24.9 - individual has healthy weight
- Value Overweight_Level_I: Body Mass Index between 25.0 and 27.4 - individual is mildly overweight
- Value Overweight_Level_II: Body Mass Index between 27.5 and 29.9 - individual is moderately overweight
- Value Obesity_Type_I: Body Mass Index between 30.0 and 34.9 - individual has mild obesity
- Value Obesity_Type_II: Body Mass Index between 35.0 and 39.9 - individual has moderate obesity
- Value Obesity_Type_III: Body Mass Index 40.0 or above - individual has severe obesity

=== DEMOGRAPHIC FEATURES ===

FEATURE: Gender (biological sex of the individual)
- Value Female: individual is female
- Value Male: individual is male

=== FAMILY HISTORY FEATURE ===

FEATURE: family_history_with_overweight (whether family members have history of overweight or obesity)
- Value no: no family history of overweight - no close family members have experienced overweight or obesity
- Value yes: family history of overweight - one or more close family members have experienced overweight or obesity

=== EATING HABITS FEATURES ===

FEATURE: FAVC (frequent consumption of high caloric food)
- Value no: does not frequently consume high caloric food - individual avoids or rarely eats high-calorie foods
- Value yes: frequently consumes high caloric food - individual regularly eats high-calorie foods

FEATURE: CAEC (consumption of food between meals - snacking behavior)
- Value no: never eats between meals - individual does not snack between main meals
- Value Sometimes: sometimes eats between meals - individual occasionally snacks between main meals
- Value Frequently: frequently eats between meals - individual often snacks between main meals
- Value Always: always eats between meals - individual consistently snacks between main meals

FEATURE: SMOKE (smoking status)
- Value no: non-smoker - individual does not smoke tobacco
- Value yes: smoker - individual smokes tobacco

FEATURE: SCC (calorie consumption monitoring - whether individual tracks caloric intake)
- Value no: does not monitor calorie consumption - individual does not track or count calories
- Value yes: monitors calorie consumption - individual actively tracks or counts caloric intake

FEATURE: CALC (frequency of alcohol consumption)
- Value no: does not consume alcohol - individual abstains from alcoholic beverages
- Value Sometimes: sometimes consumes alcohol - individual drinks alcohol occasionally
- Value Frequently: frequently consumes alcohol - individual drinks alcohol regularly
- Value Always: always consumes alcohol - individual drinks alcohol very frequently or daily

=== TRANSPORTATION FEATURE ===

FEATURE: MTRANS (main mode of transportation used)
- Value Automobile: uses automobile - individual primarily travels by car
- Value Bike: uses bicycle - individual primarily travels by bicycle
- Value Motorbike: uses motorbike - individual primarily travels by motorcycle
- Value Public_Transportation: uses public transportation - individual primarily travels by bus, metro, or other public transit
- Value Walking: walks - individual primarily travels on foot

=== NUMERICAL FEATURES (Binned) ===

FEATURE: Age (age of the individual in years, range 14-61)
- Value adolescent: adolescent age (14-19 years) - individual is a teenager
- Value young_adult: young adult age (20-29 years) - individual is in their twenties
- Value adult: adult age (30-44 years) - individual is in early to middle adulthood
- Value middle_aged: middle aged (45-61 years) - individual is in middle to late adulthood

FEATURE: Height (height of the individual in meters, range 1.45-1.98)
- Value short: short stature (1.45-1.59 meters) - individual is relatively short
- Value average: average height (1.60-1.74 meters) - individual has typical height
- Value tall: tall stature (1.75-1.98 meters) - individual is relatively tall

FEATURE: Weight (weight of the individual in kilograms, range 39-173)
- Value low: low weight (39-59 kilograms) - individual has relatively low body weight
- Value normal: normal weight (60-79 kilograms) - individual has moderate body weight
- Value high: high weight (80-109 kilograms) - individual has elevated body weight
- Value very_high: very high weight (110-173 kilograms) - individual has substantially elevated body weight

FEATURE: FCVC (frequency of vegetable consumption, scale 1-3)
- Value low: low vegetable consumption (scale value 1-1.5) - individual rarely includes vegetables in meals
- Value moderate: moderate vegetable consumption (scale value 1.5-2.5) - individual sometimes includes vegetables in meals
- Value high: high vegetable consumption (scale value 2.5-3) - individual frequently includes vegetables in meals

FEATURE: NCP (number of main meals per day, scale 1-4)
- Value one_to_two: one to two main meals (scale value 1-2) - individual eats one or two main meals daily
- Value three: three main meals (scale value 2-3) - individual eats approximately three main meals daily
- Value four_plus: four or more main meals (scale value 3-4) - individual eats four or more main meals daily

FEATURE: CH2O (daily water consumption in liters, scale 1-3)
- Value low: low water intake (less than 1.5 liters) - individual drinks relatively little water daily
- Value moderate: moderate water intake (1.5-2.5 liters) - individual drinks a moderate amount of water daily
- Value high: high water intake (more than 2.5 liters) - individual drinks substantial amounts of water daily

FEATURE: FAF (physical activity frequency per week, scale 0-3)
- Value none: no physical activity (scale value 0-0.5) - individual does not engage in regular physical activity
- Value low: low physical activity (scale value 0.5-1.5) - individual engages in minimal physical activity (about 1-2 days per week)
- Value moderate: moderate physical activity (scale value 1.5-2.5) - individual engages in regular physical activity (about 3-4 days per week)
- Value high: high physical activity (scale value 2.5-3) - individual engages in frequent physical activity (5 or more days per week)

FEATURE: TUE (time using technology devices per day in hours, scale 0-2)
- Value low: low technology use (0-0.5 hours) - individual spends minimal time on technology devices daily
- Value moderate: moderate technology use (0.5-1.5 hours) - individual spends moderate time on technology devices daily
- Value high: high technology use (1.5-2 hours) - individual spends substantial time on technology devices daily

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "NObeyesdad_Normal_Weight", "Gender_Female", "Age_young_adult") and the value is the complete description string.

{
  "NObeyesdad_Insufficient_Weight": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NObeyesdad_Normal_Weight": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NObeyesdad_Overweight_Level_I": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NObeyesdad_Overweight_Level_II": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NObeyesdad_Obesity_Type_I": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NObeyesdad_Obesity_Type_II": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NObeyesdad_Obesity_Type_III": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Gender_Female": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Gender_Male": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "family_history_with_overweight_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "family_history_with_overweight_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FAVC_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FAVC_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CAEC_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CAEC_Sometimes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CAEC_Frequently": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CAEC_Always": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SMOKE_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SMOKE_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SCC_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "SCC_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CALC_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CALC_Sometimes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CALC_Frequently": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CALC_Always": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "MTRANS_Automobile": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "MTRANS_Bike": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "MTRANS_Motorbike": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "MTRANS_Public_Transportation": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "MTRANS_Walking": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Age_adolescent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Age_young_adult": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Age_adult": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Age_middle_aged": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Height_short": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Height_average": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Height_tall": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Weight_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Weight_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Weight_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Weight_very_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FCVC_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FCVC_moderate": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FCVC_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NCP_one_to_two": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NCP_three": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "NCP_four_plus": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CH2O_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CH2O_moderate": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "CH2O_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FAF_none": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FAF_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FAF_moderate": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "FAF_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TUE_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TUE_moderate": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "TUE_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 56 feature-value pairs listed above.
```

---

## 16. Caesarian Section


### Prompt:

```
You are an expert in obstetrics, maternal-fetal medicine, and clinical decision support systems specializing in childbirth delivery methods and cesarean section indications. Generate comprehensive descriptions for categorical feature values used in predicting whether a cesarean section is required for pregnant women. This dataset contains information about cesarean section results of 80 pregnant women with the most important characteristics of delivery problems in the medical field.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of cesarean section decision-making.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of requiring a cesarean section.
[PATTERN] 2-3 sentences: Typical clinical scenarios or patient profiles where this value commonly occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "cesarean section" not "C-section")
- NO obscure jargon - descriptions should be understandable to medical students and healthcare professionals
- Reference concepts like maternal health, fetal distress, labor progression, and delivery risk factors where helpful
- Consider how these clinical factors relate to the decision between vaginal delivery and cesarean section

CLINICAL CONTEXT FOR CESAREAN SECTION DECISION:
- Cesarean section is a surgical procedure to deliver a baby through incisions in the abdomen and uterus
- The decision for cesarean section depends on maternal health conditions, fetal status, and labor progression
- Common indications include fetal distress, failure to progress in labor, abnormal presentation, and maternal health complications
- Blood pressure abnormalities during pregnancy can indicate conditions like preeclampsia requiring surgical intervention
- Heart problems in the mother may necessitate cesarean delivery to reduce cardiac stress during labor
- Previous cesarean deliveries and multiparity affect the decision-making process for subsequent deliveries
- Premature and post-term deliveries carry different risk profiles affecting delivery method decisions

Here are ALL the feature-value pairs that need descriptions:

=== TARGET VARIABLE (Cesarean Section Outcome) ===

FEATURE: Caesarian (whether cesarean section was performed)
- Value 0: no cesarean section - vaginal delivery was performed successfully
- Value 1: cesarean section - surgical delivery was performed

=== MATERNAL CHARACTERISTICS ===

FEATURE: Age (age of the pregnant woman in years, range 17-40)
- Value young: young maternal age (17-22 years) - woman is in late adolescence to early adulthood
- Value prime: prime maternal age (23-29 years) - woman is in optimal reproductive years
- Value advanced: advanced maternal age (30-35 years) - woman is approaching or at advanced maternal age threshold
- Value high_risk: high-risk maternal age (36-40 years) - woman is at or above age associated with increased pregnancy risks

FEATURE: Delivery_number (number of previous deliveries including current pregnancy)
- Value 1: first delivery (primipara) - woman is giving birth for the first time
- Value 2: second delivery - woman has had one previous delivery
- Value 3: third delivery - woman has had two previous deliveries
- Value 4: fourth delivery (grand multipara) - woman has had three or more previous deliveries

=== DELIVERY TIMING FEATURE ===

FEATURE: Delivery_time (timing of delivery relative to expected due date)
- Value 0: timely delivery - delivery occurring at or near the expected due date (37-42 weeks gestation)
- Value 1: premature delivery - delivery occurring before the expected due date (before 37 weeks gestation)
- Value 2: late delivery (post-term) - delivery occurring after the expected due date (after 42 weeks gestation)

=== MATERNAL HEALTH CONDITION FEATURES ===

FEATURE: Blood_Pressure (blood pressure status during pregnancy)
- Value 0: low blood pressure (hypotension) - maternal blood pressure is below normal range
- Value 1: normal blood pressure (normotensive) - maternal blood pressure is within healthy range
- Value 2: high blood pressure (hypertension) - maternal blood pressure is elevated above normal range

FEATURE: Heart_Problem (presence of cardiac complications)
- Value 0: no heart problem (apt) - mother has no cardiac issues and is suitable for vaginal delivery stress
- Value 1: heart problem present (inept) - mother has cardiac complications affecting delivery method decision

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "Caesarian_0", "Age_young", "Blood_Pressure_1") and the value is the complete description string.

{
  "Caesarian_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Caesarian_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Age_young": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Age_prime": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Age_advanced": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Age_high_risk": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Delivery_number_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Delivery_number_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Delivery_number_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Delivery_number_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Delivery_time_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Delivery_time_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Delivery_time_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Blood_Pressure_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Blood_Pressure_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Blood_Pressure_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Heart_Problem_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "Heart_Problem_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 18 feature-value pairs listed above.
```

---

## 17. Heart Disease (Cleveland)

------

### Prompt:

```
You are an expert in cardiology, cardiovascular diagnostics, and clinical risk assessment specializing in coronary artery disease prediction. Generate comprehensive descriptions for categorical feature values used in a heart disease diagnosis prediction task. This dataset contains clinical records from 303 patients at the Cleveland Clinic Foundation, using 13 diagnostic features to predict the presence or absence of heart disease based on angiographic disease status (greater than 50 percent diameter narrowing in any major coronary vessel).

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of heart disease diagnosis.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of coronary artery disease presence or absence.
[PATTERN] 2-3 sentences: Typical clinical scenarios or patient profiles where this value commonly occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "electrocardiogram" not "ECG", "ST segment" is acceptable as it is a standard waveform label)
- NO obscure jargon - descriptions should be understandable to medical students and general healthcare readers
- Reference concepts like myocardial ischemia, coronary blood flow, cardiac stress testing, and arterial narrowing where helpful
- Consider how these clinical findings relate to the likelihood of significant coronary artery disease

CLINICAL CONTEXT FOR HEART DISEASE DIAGNOSIS:
- Coronary artery disease is caused by narrowing of the coronary arteries due to plaque buildup (atherosclerosis), reducing blood flow to the heart muscle
- The gold standard for diagnosis is coronary angiography, which directly visualizes arterial narrowing; this dataset defines disease as greater than 50 percent diameter narrowing in any major vessel
- Chest pain type is a critical diagnostic clue: typical angina strongly suggests cardiac origin, while asymptomatic patients with disease may have silent ischemia
- Exercise stress testing reveals how the heart responds to physical exertion; ST segment depression during exercise suggests inadequate blood supply to the heart muscle
- Maximum heart rate achieved during exercise reflects cardiovascular fitness and cardiac reserve
- Thallium stress testing (nuclear imaging) evaluates heart muscle blood flow at rest and during stress; defects indicate areas of reduced perfusion
- The number of major coronary vessels visibly affected on fluoroscopy directly correlates with disease severity
- Risk factors such as age, sex, high blood pressure, elevated cholesterol, and diabetes increase the probability of coronary artery disease

Here are ALL the feature-value pairs that need descriptions:

=== TARGET VARIABLE (Heart Disease Diagnosis) ===

FEATURE: num (angiographic disease status - the diagnosis of heart disease)
- Value 0: no heart disease - less than 50 percent diameter narrowing in all major coronary vessels (absence of significant coronary artery disease)
- Value 1: heart disease present - greater than 50 percent diameter narrowing in at least one major coronary vessel (presence of significant coronary artery disease, originally coded as values 1 through 4 indicating increasing severity)

=== DEMOGRAPHIC FEATURES ===

FEATURE: sex (biological sex of the patient)
- Value 0: female - patient is biologically female
- Value 1: male - patient is biologically male

FEATURE: age (patient age in years, range 29-77)
- Value young: younger patient (29-44 years) - patient is in young to early middle adulthood
- Value middle: middle-aged patient (45-59 years) - patient is in the primary risk age range for coronary artery disease
- Value older: older patient (60-77 years) - patient is at advanced age with accumulated cardiovascular risk

=== SYMPTOM FEATURES ===

FEATURE: cp (chest pain type experienced by the patient)
- Value 1: typical angina - chest pain with all three characteristics of classic angina: substernal location, provoked by exertion or emotional stress, and relieved by rest or nitroglycerin
- Value 2: atypical angina - chest pain that meets two of the three classic angina characteristics
- Value 3: non-anginal pain - chest pain that meets one or none of the classic angina characteristics, likely non-cardiac in origin
- Value 4: asymptomatic - patient reports no chest pain symptoms

=== RESTING CLINICAL MEASUREMENTS ===

FEATURE: trestbps (resting blood pressure measured upon hospital admission, in millimeters of mercury, range 94-200)
- Value normal: normal resting blood pressure (less than 120 millimeters of mercury) - blood pressure within the healthy range at rest
- Value elevated: elevated resting blood pressure (120-140 millimeters of mercury) - blood pressure in the prehypertensive to mildly hypertensive range
- Value high: high resting blood pressure (greater than 140 millimeters of mercury) - blood pressure in the hypertensive range indicating significant cardiovascular strain

FEATURE: chol (serum cholesterol level in milligrams per deciliter, range 126-564)
- Value desirable: desirable cholesterol level (less than 200 milligrams per deciliter) - serum cholesterol within the recommended healthy range
- Value borderline_high: borderline high cholesterol level (200-239 milligrams per deciliter) - serum cholesterol moderately elevated above desirable range
- Value high: high cholesterol level (240 milligrams per deciliter or greater) - serum cholesterol significantly elevated, indicating increased atherosclerotic risk

FEATURE: fbs (whether fasting blood sugar exceeds 120 milligrams per deciliter)
- Value 0: fasting blood sugar 120 milligrams per deciliter or below - fasting glucose within normal limits, no indication of diabetes
- Value 1: fasting blood sugar above 120 milligrams per deciliter - elevated fasting glucose suggesting possible diabetes mellitus, a major cardiovascular risk factor

FEATURE: restecg (resting electrocardiogram results)
- Value 0: normal - resting electrocardiogram shows no significant abnormalities
- Value 1: ST-T wave abnormality - resting electrocardiogram shows T wave inversions and/or ST elevation or depression greater than 0.05 millivolts, suggesting possible myocardial ischemia or other cardiac abnormality
- Value 2: left ventricular hypertrophy - resting electrocardiogram shows probable or definite left ventricular hypertrophy by Estes criteria, indicating thickening of the heart's main pumping chamber wall

=== EXERCISE STRESS TEST FEATURES ===

FEATURE: thalach (maximum heart rate achieved during exercise stress testing, in beats per minute, range 71-202)
- Value low: low maximum heart rate (less than 120 beats per minute) - patient achieved a low peak heart rate during exercise, suggesting poor cardiovascular fitness or chronotropic incompetence
- Value moderate: moderate maximum heart rate (120-160 beats per minute) - patient achieved a moderate peak heart rate during exercise
- Value high: high maximum heart rate (greater than 160 beats per minute) - patient achieved a high peak heart rate during exercise, indicating good cardiovascular reserve and exercise capacity

FEATURE: exang (exercise-induced angina during stress testing)
- Value 0: no exercise-induced angina - patient did not experience chest pain during exercise stress testing
- Value 1: exercise-induced angina present - patient experienced chest pain during exercise stress testing, suggesting that physical exertion provokes myocardial ischemia

FEATURE: oldpeak (ST segment depression induced by exercise relative to rest, measured in millivolts, range 0-6.2)
- Value none: no ST depression (0 millivolts) - exercise did not induce any ST segment depression compared to the resting baseline, suggesting no exercise-induced ischemia
- Value mild: mild ST depression (0.1-2.0 millivolts) - exercise induced mild to moderate ST segment depression, suggesting possible myocardial ischemia under stress
- Value significant: significant ST depression (greater than 2.0 millivolts) - exercise induced marked ST segment depression, strongly suggesting significant myocardial ischemia

FEATURE: slope (slope of the peak exercise ST segment)
- Value 1: upsloping - the ST segment slopes upward during peak exercise, which is generally considered a normal or less concerning finding
- Value 2: flat - the ST segment remains flat during peak exercise, which is a moderately concerning finding suggestive of possible ischemia
- Value 3: downsloping - the ST segment slopes downward during peak exercise, which is the most concerning pattern and strongly suggestive of significant myocardial ischemia

=== IMAGING AND FLUOROSCOPY FEATURES ===

FEATURE: ca (number of major coronary vessels colored by fluoroscopy, range 0-3)
- Value 0: zero major vessels colored - no major coronary vessels show significant narrowing on fluoroscopy
- Value 1: one major vessel colored - one major coronary vessel shows significant narrowing on fluoroscopy, indicating single-vessel disease
- Value 2: two major vessels colored - two major coronary vessels show significant narrowing on fluoroscopy, indicating double-vessel disease
- Value 3: three major vessels colored - three major coronary vessels show significant narrowing on fluoroscopy, indicating triple-vessel disease with the most extensive coronary involvement

FEATURE: thal (thallium stress test result - nuclear imaging of heart muscle blood flow)
- Value 3: normal - thallium stress test shows normal blood flow to the heart muscle both at rest and during exercise
- Value 6: fixed defect - thallium stress test shows a region of reduced blood flow that is present both at rest and during exercise, typically indicating scarred heart tissue from a previous heart attack
- Value 7: reversible defect - thallium stress test shows a region of reduced blood flow during exercise that returns to normal at rest, indicating a viable but underperfused area of heart muscle due to coronary artery narrowing

=== MISSING VALUES ===

FEATURE: missing (missing data indicator for features with incomplete records)
- Value missing: value not recorded - clinical measurement was not obtained or documented for this patient (applies to 4 missing values in the major vessels feature and 2 missing values in the thallium test feature)

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "num_0", "sex_1", "cp_4", "age_middle", "thal_7") and the value is the complete description string.

{
  "num_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "num_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sex_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sex_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_young": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_middle": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_older": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "cp_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "cp_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "cp_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "cp_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "trestbps_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "trestbps_elevated": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "trestbps_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "chol_desirable": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "chol_borderline_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "chol_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fbs_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "fbs_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "restecg_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "restecg_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "restecg_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thalach_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thalach_moderate": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thalach_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "exang_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "exang_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "oldpeak_none": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "oldpeak_mild": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "oldpeak_significant": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "slope_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "slope_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "slope_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "ca_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "ca_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "ca_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "ca_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thal_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thal_6": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "thal_7": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "missing": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 41 feature-value pairs listed above. Every single key shown in the JSON template must appear in your output.
```

---

## 18. Statlog Australian

------

### Prompt:

```
You are an expert in consumer credit risk assessment, financial underwriting, and statistical classification specializing in credit approval prediction. Generate comprehensive descriptions for categorical feature values used in predicting whether a credit card application will be approved or rejected. This dataset contains 690 credit card applications from an Australian financial institution, with 14 predictive features used to determine application outcomes.

IMPORTANT NOTE: All attribute names and values in this dataset have been replaced with anonymized symbols to protect data confidentiality. While the exact meaning of each attribute is unknown, the dataset is known to concern credit card application decisions. Descriptions should focus on the structural role of each feature within the credit assessment framework and how different values relate to approval outcomes, acknowledging the anonymized nature of the data.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of credit application assessment.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of credit approval or rejection.
[PATTERN] 2-3 sentences: Typical patterns or scenarios where this value commonly appears and its relationship to application outcomes.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms
- NO obscure jargon - descriptions should be understandable to financial analysts and general readers
- Acknowledge the anonymized nature of all features while providing useful contextual descriptions
- Reference concepts like creditworthiness, financial risk, applicant profile, repayment capacity, and default probability where helpful
- For anonymized categorical features, describe the STRUCTURAL ROLE of having a specific category assignment and how variation across categories affects credit decisions
- For anonymized continuous features that are discretized, describe the relative position (low/medium/high) within the observed range and its general relationship to credit outcomes

CREDIT ASSESSMENT CONTEXT:
- Credit card approval decisions typically consider factors such as income, employment status, credit history, existing debts, age, assets, and other financial indicators
- All 14 features in this dataset have been anonymized, so their exact real-world meaning is unknown, but they collectively capture applicant characteristics relevant to credit risk
- The dataset contains a mix of 8 categorical features (with 2 to 14 possible values) and 6 continuous features, providing a diverse information profile for each applicant
- Binary categorical features (with true/false values) likely represent yes/no conditions relevant to creditworthiness
- Multi-valued categorical features likely represent classification categories such as employment type, region, or industry
- Continuous features likely represent numerical measurements such as income, age, account balance, or debt amounts
- The approval rate is approximately 44.5 percent, meaning the dataset is moderately balanced with a slight majority of rejections
- Missing values (affecting 5 percent of cases) were imputed with the mode for categorical features and the mean for continuous features

Here are ALL the feature-value pairs that need descriptions:

=== TARGET VARIABLE (Credit Application Outcome) ===

FEATURE: A15 (credit card application decision)
- Value 0: application rejected - the credit card application was denied (originally coded as "-" or class 1)
- Value 1: application approved - the credit card application was approved (originally coded as "+" or class 2)

=== BINARY CATEGORICAL FEATURES ===

FEATURE: A1 (anonymized binary categorical attribute, originally coded as "a" and "b")
- Value 0: category a - the applicant belongs to the first category of this binary attribute
- Value 1: category b - the applicant belongs to the second category of this binary attribute

FEATURE: A8 (anonymized binary categorical attribute, originally coded as "t" and "f" representing true/false)
- Value 0: false condition - the applicant does not satisfy this binary condition
- Value 1: true condition - the applicant satisfies this binary condition

FEATURE: A9 (anonymized binary categorical attribute, originally coded as "t" and "f" representing true/false)
- Value 0: false condition - the applicant does not satisfy this binary condition
- Value 1: true condition - the applicant satisfies this binary condition

FEATURE: A11 (anonymized binary categorical attribute, originally coded as "t" and "f" representing true/false)
- Value 0: false condition - the applicant does not satisfy this binary condition
- Value 1: true condition - the applicant satisfies this binary condition

=== MULTI-VALUED CATEGORICAL FEATURES ===

FEATURE: A4 (anonymized categorical attribute with 3 categories, originally coded as "p", "g", "gg")
- Value 1: category p - the first of three categories for this attribute
- Value 2: category g - the second of three categories for this attribute
- Value 3: category gg - the third of three categories for this attribute

FEATURE: A5 (anonymized categorical attribute with 14 categories, originally coded as ff, d, i, k, j, aa, m, c, w, e, q, r, cc, x)
- Value 1: category ff - one of 14 possible categories for this attribute
- Value 2: category d - one of 14 possible categories for this attribute
- Value 3: category i - one of 14 possible categories for this attribute
- Value 4: category k - one of 14 possible categories for this attribute
- Value 5: category j - one of 14 possible categories for this attribute
- Value 6: category aa - one of 14 possible categories for this attribute
- Value 7: category m - one of 14 possible categories for this attribute
- Value 8: category c - one of 14 possible categories for this attribute
- Value 9: category w - one of 14 possible categories for this attribute
- Value 10: category e - one of 14 possible categories for this attribute
- Value 11: category q - one of 14 possible categories for this attribute
- Value 12: category r - one of 14 possible categories for this attribute
- Value 13: category cc - one of 14 possible categories for this attribute
- Value 14: category x - one of 14 possible categories for this attribute

FEATURE: A6 (anonymized categorical attribute with 8 categories present in the data, originally coded as ff, dd, j, bb, v, n, o, h, z; value 6 does not appear in the dataset)
- Value 1: category ff - one of 8 categories observed in the data for this attribute
- Value 2: category dd - one of 8 categories observed in the data for this attribute
- Value 3: category j - one of 8 categories observed in the data for this attribute
- Value 4: category bb - one of 8 categories observed in the data for this attribute, the most frequent value (408 of 690 cases)
- Value 5: category v - one of 8 categories observed in the data for this attribute
- Value 7: category o - one of 8 categories observed in the data for this attribute (note: value 6 is absent from the data)
- Value 8: category h - one of 8 categories observed in the data for this attribute
- Value 9: category z - one of 8 categories observed in the data for this attribute

FEATURE: A12 (anonymized categorical attribute with 3 categories, originally coded as "s", "g", "p")
- Value 1: category s - the first of three categories for this attribute
- Value 2: category g - the second of three categories for this attribute, the dominant value (625 of 690 cases)
- Value 3: category p - the third of three categories for this attribute

=== CONTINUOUS FEATURES (discretized into categories) ===

FEATURE: A2 (anonymized continuous attribute, range 13.75-80.25, mean 31.57)
- Value low: low range of A2 (below 25) - applicant's value for this continuous attribute falls in the lower portion of the observed distribution
- Value medium: medium range of A2 (25-45) - applicant's value for this continuous attribute falls in the middle portion of the observed distribution
- Value high: high range of A2 (above 45) - applicant's value for this continuous attribute falls in the upper portion of the observed distribution

FEATURE: A3 (anonymized continuous attribute, range 0-28, mean 4.76)
- Value low: low range of A3 (below 3) - applicant's value for this continuous attribute falls in the lower portion of the observed distribution
- Value medium: medium range of A3 (3-10) - applicant's value for this continuous attribute falls in the middle portion of the observed distribution
- Value high: high range of A3 (above 10) - applicant's value for this continuous attribute falls in the upper portion of the observed distribution

FEATURE: A7 (anonymized continuous attribute, range 0-28.5, mean 2.22)
- Value low: low range of A7 (below 1) - applicant's value for this continuous attribute falls in the lower portion of the observed distribution
- Value medium: medium range of A7 (1-5) - applicant's value for this continuous attribute falls in the middle portion of the observed distribution
- Value high: high range of A7 (above 5) - applicant's value for this continuous attribute falls in the upper portion of the observed distribution

FEATURE: A10 (anonymized continuous attribute, range 0-67, mean 2.40, with 23 unique integer-like values)
- Value low: low range of A10 (0) - applicant has a zero value for this continuous attribute, the most common observation
- Value medium: medium range of A10 (1-10) - applicant's value for this continuous attribute is in the low-to-moderate positive range
- Value high: high range of A10 (above 10) - applicant's value for this continuous attribute falls in the upper portion of the observed distribution

FEATURE: A13 (anonymized continuous attribute, range 0-2000, mean 184.01)
- Value low: low range of A13 (below 100) - applicant's value for this continuous attribute falls in the lower portion of the observed distribution
- Value medium: medium range of A13 (100-400) - applicant's value for this continuous attribute falls in the middle portion of the observed distribution
- Value high: high range of A13 (above 400) - applicant's value for this continuous attribute falls in the upper portion of the observed distribution

FEATURE: A14 (anonymized continuous attribute, range 1-100001, mean 1018.39, median 6)
- Value low: low range of A14 (below 10) - applicant's value for this continuous attribute falls in the lower portion of the observed distribution, near the median
- Value medium: medium range of A14 (10-500) - applicant's value for this continuous attribute falls in the middle portion of the observed distribution
- Value high: high range of A14 (above 500) - applicant's value for this continuous attribute falls in the upper portion of the heavily right-skewed distribution

=== MISSING VALUES ===

FEATURE: missing (missing data indicator)
- Value missing: value not recorded - the applicant's data for this attribute was not available and has been imputed with the mode (for categorical features) or mean (for continuous features)

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "A15_0", "A1_1", "A5_8", "A2_low") and the value is the complete description string.

{
  "A15_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A15_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A1_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A1_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A8_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A8_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A9_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A9_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A11_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A11_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A4_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A4_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A4_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_6": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_7": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_8": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_10": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_11": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_12": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_13": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A5_14": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A6_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A6_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A6_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A6_4": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A6_5": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A6_7": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A6_8": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A6_9": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A12_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A12_2": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A12_3": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A2_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A2_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A2_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A3_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A3_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A3_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A7_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A7_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A7_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A10_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A10_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A10_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A13_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A13_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A13_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A14_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A14_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "A14_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "missing": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 57 feature-value pairs listed above. Every single key shown in the JSON template must appear in your output.
```

---

## 19. Chronic Kidney Disease

------

### Prompt:

```
You are an expert in nephrology, internal medicine, and clinical diagnostics specializing in chronic kidney disease identification and staging. Generate comprehensive descriptions for categorical feature values used in a chronic kidney disease diagnosis prediction task. This dataset contains 400 patients from Apollo Hospitals in Karaikudi, India, and the goal is to predict whether each patient has chronic kidney disease based on demographic information, urinalysis results, blood biochemistry, hematological values, comorbidity history, and clinical signs.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of chronic kidney disease assessment.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of a chronic kidney disease diagnosis.
[PATTERN] 2-3 sentences: Typical clinical patterns or scenarios where this value commonly appears.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms (write "milligrams per deciliter" not "mg/dL", write "milliequivalents per liter" not "mEq/L", write "millimeters of mercury" not "mmHg", write "chronic kidney disease" not "CKD")
- NO obscure jargon - descriptions should be understandable to medical students and general healthcare readers
- Reference concepts like glomerular filtration rate, renal function, nephron loss, proteinuria, electrolyte balance, and disease staging where helpful
- Consider how these clinical findings interact to influence chronic kidney disease diagnosis

CLINICAL CONTEXT FOR CHRONIC KIDNEY DISEASE DIAGNOSIS:
- Chronic kidney disease is defined as persistent kidney damage or reduced kidney function (glomerular filtration rate below 60 milliliters per minute) lasting more than 3 months
- Serum creatinine and blood urea nitrogen are the primary blood markers of kidney filtration function; their elevation indicates reduced glomerular filtration rate and accumulating waste products
- Urinalysis provides critical early indicators: proteinuria (albumin in urine) is often the earliest sign of kidney damage, low urine specific gravity indicates impaired concentrating ability, and the presence of red blood cells, white blood cells, or bacteria in urine suggests active kidney inflammation or infection
- The two leading causes of chronic kidney disease are diabetes mellitus and hypertension, which together account for the majority of cases; their presence as comorbidities greatly increases the probability of kidney disease
- Chronic kidney disease causes progressive anemia because damaged kidneys produce insufficient erythropoietin (the hormone that stimulates red blood cell production), resulting in low hemoglobin, low packed cell volume, and low red blood cell counts
- Electrolyte disturbances are hallmarks of advanced kidney disease: hyperkalemia (elevated potassium) is a dangerous complication due to impaired renal potassium excretion, and hyponatremia (low sodium) can result from fluid retention and dilution
- Elevated blood glucose is both a cause and consequence of kidney disease, as diabetic nephropathy is the leading cause of chronic kidney disease worldwide
- Physical signs of advanced kidney disease include pedal edema (foot and ankle swelling from fluid retention), poor appetite, and clinical anemia
- Coronary artery disease frequently co-occurs with chronic kidney disease due to shared risk factors and the cardiovascular burden of uremia
- In this dataset, 250 of 400 patients (62.5 percent) have chronic kidney disease and 150 (37.5 percent) do not, indicating a moderate class imbalance favoring the disease class
- The dataset has substantial missing values (1012 missing cells across 242 patients), particularly severe for red blood cells in urine (38 percent missing), red blood cell count (33 percent missing), white blood cell count (27 percent missing), sodium and potassium (22 percent each)

Here are ALL the feature-value pairs that need descriptions:

=== TARGET CLASS (Diagnosis Outcome) ===

FEATURE: class (chronic kidney disease diagnosis)
- Value ckd: chronic kidney disease - patient is diagnosed with chronic kidney disease (250 of 400 patients, 62.5 percent)
- Value notckd: not chronic kidney disease - patient does not have chronic kidney disease (150 of 400 patients, 37.5 percent)

=== DEMOGRAPHIC FEATURES ===

FEATURE: age (patient age in years, range 2-90, mean 51.5; discretized into age groups)
- Value young: young patient (under 40 years) - patient is a younger adult or child (87 of 391 patients with recorded data)
- Value middle: middle-aged patient (40-60 years) - patient is in the most common age range for chronic kidney disease development (153 of 391 patients with recorded data)
- Value older: older patient (over 60 years) - patient is at an age where kidney function naturally declines and disease prevalence increases (151 of 391 patients with recorded data)

=== VITAL SIGNS ===

FEATURE: bp (blood pressure in millimeters of mercury, range 50-180, mean 76.5; discretized based on clinical thresholds)
- Value normal: normal blood pressure (below 80 millimeters of mercury) - blood pressure within the normal range (188 of 388 patients with recorded data)
- Value elevated: elevated blood pressure (80-100 millimeters of mercury) - blood pressure above normal but below the clearly hypertensive range (169 of 388 patients with recorded data)
- Value high: high blood pressure (above 100 millimeters of mercury) - blood pressure in the hypertensive range indicating increased cardiovascular and renal risk (31 of 388 patients with recorded data)

=== URINALYSIS FEATURES ===

FEATURE: sg (urine specific gravity, reflecting the kidney's ability to concentrate urine; 5 discrete values from 1.005 to 1.025; grouped by clinical significance)
- Value low: low specific gravity (1.005-1.010) - dilute urine indicating impaired renal concentrating ability (91 of 353 patients with recorded data)
- Value medium: medium specific gravity (1.015) - intermediate urine concentration (75 of 353 patients with recorded data)
- Value high: high specific gravity (1.020-1.025) - concentrated urine indicating preserved renal concentrating ability (187 of 353 patients with recorded data)

FEATURE: al (urinary albumin level on a semiquantitative scale of 0 to 5; grouped by clinical severity of proteinuria)
- Value absent: no albumin detected (level 0) - no protein detected in urine by dipstick test, indicating normal glomerular permeability (199 of 354 patients with recorded data)
- Value mild: mild proteinuria (level 1-2) - small amounts of albumin detected in urine, suggesting early glomerular damage (87 of 354 patients with recorded data)
- Value heavy: heavy proteinuria (level 3-5) - large amounts of albumin detected in urine, indicating significant glomerular damage with substantial protein loss (68 of 354 patients with recorded data)

FEATURE: su (urinary sugar level on a semiquantitative scale of 0 to 5; grouped by clinical significance)
- Value absent: no sugar detected (level 0) - no glucose detected in urine, indicating normal blood glucose levels or intact renal glucose reabsorption (290 of 351 patients with recorded data)
- Value mild: mild glycosuria (level 1-2) - small amounts of glucose detected in urine, suggesting mildly elevated blood glucose exceeding the renal glucose threshold (31 of 351 patients with recorded data)
- Value heavy: heavy glycosuria (level 3-5) - large amounts of glucose detected in urine, indicating significantly elevated blood glucose as seen in poorly controlled diabetes (30 of 351 patients with recorded data)

FEATURE: rbc (red blood cells in urine sediment microscopic examination)
- Value normal: normal red blood cells - no significant red blood cells observed in urine sediment (201 of 248 patients with recorded data)
- Value abnormal: abnormal red blood cells - significant red blood cells observed in urine sediment, indicating hematuria from glomerular or urinary tract pathology (47 of 248 patients with recorded data)

FEATURE: pc (pus cells in urine sediment microscopic examination, reflecting white blood cell presence)
- Value normal: normal pus cells - no significant white blood cells observed in urine sediment (259 of 335 patients with recorded data)
- Value abnormal: abnormal pus cells - significant white blood cells observed in urine sediment, indicating urinary tract inflammation or infection (76 of 335 patients with recorded data)

FEATURE: pcc (pus cell clumps in urine, indicating aggregated white blood cells)
- Value present: pus cell clumps present - aggregated white blood cells detected in urine, a strong indicator of active urinary tract infection or severe renal inflammation (42 of 396 patients with recorded data)
- Value notpresent: pus cell clumps not present - no aggregated white blood cells in urine (354 of 396 patients with recorded data)

FEATURE: ba (bacteria in urine)
- Value present: bacteria present - bacteria detected in urine specimen, indicating urinary tract infection or bacterial contamination (22 of 396 patients with recorded data)
- Value notpresent: bacteria not present - no bacteria detected in urine specimen (374 of 396 patients with recorded data)

=== BLOOD BIOCHEMISTRY (discretized based on clinical reference ranges) ===

FEATURE: bgr (random blood glucose level in milligrams per deciliter, range 22-490, mean 148.0)
- Value normal: normal blood glucose (below 140 milligrams per deciliter) - random blood glucose within the normal range (241 of 356 patients with recorded data)
- Value elevated: elevated blood glucose (140-200 milligrams per deciliter) - blood glucose above normal suggesting impaired glucose tolerance or early diabetes (43 of 356 patients with recorded data)
- Value high: high blood glucose (above 200 milligrams per deciliter) - blood glucose in the diabetic range indicating poorly controlled diabetes mellitus (72 of 356 patients with recorded data)

FEATURE: bu (blood urea nitrogen level in milligrams per deciliter, range 1.5-391, mean 57.4)
- Value normal: normal blood urea (below 40 milligrams per deciliter) - blood urea within the normal range indicating adequate renal waste clearance (175 of 381 patients with recorded data)
- Value elevated: elevated blood urea (40-80 milligrams per deciliter) - blood urea above normal indicating reduced renal filtration and waste accumulation (130 of 381 patients with recorded data)
- Value high: highly elevated blood urea (above 80 milligrams per deciliter) - markedly elevated blood urea indicating severe renal dysfunction with significant waste retention (76 of 381 patients with recorded data)

FEATURE: sc (serum creatinine level in milligrams per deciliter, range 0.4-76, mean 3.07)
- Value normal: normal serum creatinine (below 1.4 milligrams per deciliter) - serum creatinine within the normal range indicating preserved glomerular filtration (198 of 383 patients with recorded data)
- Value elevated: elevated serum creatinine (1.4-4.0 milligrams per deciliter) - serum creatinine above normal indicating moderate reduction in kidney filtration function (117 of 383 patients with recorded data)
- Value high: highly elevated serum creatinine (above 4.0 milligrams per deciliter) - markedly elevated serum creatinine indicating severe kidney dysfunction with substantially reduced glomerular filtration rate (68 of 383 patients with recorded data)

FEATURE: sod (serum sodium level in milliequivalents per liter, range 4.5-163, mean 137.5)
- Value low: low sodium (below 135 milliequivalents per liter) - serum sodium below the normal range, a condition known as hyponatremia, often resulting from fluid retention in kidney disease (64 of 313 patients with recorded data)
- Value normal: normal sodium (135-145 milliequivalents per liter) - serum sodium within the normal range indicating adequate renal sodium regulation (197 of 313 patients with recorded data)
- Value high: high sodium (above 145 milliequivalents per liter) - serum sodium above the normal range, a condition known as hypernatremia, which can occur with dehydration or impaired renal water handling (52 of 313 patients with recorded data)

FEATURE: pot (serum potassium level in milliequivalents per liter, range 2.5-47, mean 4.63)
- Value low: low potassium (below 3.5 milliequivalents per liter) - serum potassium below the normal range, a condition known as hypokalemia (20 of 312 patients with recorded data)
- Value normal: normal potassium (3.5-5.5 milliequivalents per liter) - serum potassium within the normal range (269 of 312 patients with recorded data)
- Value high: high potassium (above 5.5 milliequivalents per liter) - serum potassium above the normal range, a condition known as hyperkalemia, which is a dangerous complication of kidney disease due to impaired renal potassium excretion (23 of 312 patients with recorded data)

=== HEMATOLOGICAL VALUES (discretized based on clinical reference ranges) ===

FEATURE: hemo (hemoglobin level in grams per deciliter, range 3.1-17.8, mean 12.53)
- Value low: low hemoglobin (below 10 grams per deciliter) - hemoglobin significantly below normal indicating moderate to severe anemia, commonly caused by insufficient erythropoietin production in kidney disease (72 of 348 patients with recorded data)
- Value moderate: moderate hemoglobin (10-14 grams per deciliter) - hemoglobin in the low-normal to mildly reduced range (151 of 348 patients with recorded data)
- Value normal: normal hemoglobin (above 14 grams per deciliter) - hemoglobin within the normal range indicating adequate red blood cell production (125 of 348 patients with recorded data)

FEATURE: pcv (packed cell volume as a percentage, also known as hematocrit, range 9-54, mean 38.9)
- Value low: low packed cell volume (below 30 percent) - hematocrit significantly below normal indicating anemia with reduced oxygen-carrying capacity (55 of 329 patients with recorded data)
- Value normal: normal packed cell volume (30-45 percent) - hematocrit within the normal range (180 of 329 patients with recorded data)
- Value high: high packed cell volume (above 45 percent) - hematocrit at the upper end of or above the normal range, indicating well-preserved red blood cell mass (94 of 329 patients with recorded data)

FEATURE: wbcc (white blood cell count in cells per cubic millimeter, range 2200-26400, mean 8406)
- Value low: low white blood cell count (below 4500 cells per cubic millimeter) - white blood cells below the normal range, suggesting possible immune suppression or bone marrow effects (14 of 294 patients with recorded data)
- Value normal: normal white blood cell count (4500-11000 cells per cubic millimeter) - white blood cells within the normal range (240 of 294 patients with recorded data)
- Value high: high white blood cell count (above 11000 cells per cubic millimeter) - white blood cells above the normal range, suggesting active infection, inflammation, or stress response (40 of 294 patients with recorded data)

FEATURE: rbcc (red blood cell count in millions per cubic millimeter, range 2.1-8.0, mean 4.71)
- Value low: low red blood cell count (below 3.5 millions per cubic millimeter) - red blood cells significantly below normal indicating anemia, commonly resulting from decreased erythropoietin production in kidney disease (36 of 269 patients with recorded data)
- Value normal: normal red blood cell count (3.5-5.5 millions per cubic millimeter) - red blood cells within the normal range (167 of 269 patients with recorded data)
- Value high: high red blood cell count (above 5.5 millions per cubic millimeter) - red blood cells at the upper end of or above the normal range (66 of 269 patients with recorded data)

=== COMORBIDITY HISTORY ===

FEATURE: htn (whether the patient has hypertension)
- Value yes: hypertension present - patient has been diagnosed with high blood pressure, one of the two leading causes of chronic kidney disease (147 of 398 patients with recorded data)
- Value no: no hypertension - patient does not have a diagnosis of high blood pressure (251 of 398 patients with recorded data)

FEATURE: dm (whether the patient has diabetes mellitus)
- Value yes: diabetes mellitus present - patient has been diagnosed with diabetes, the single leading cause of chronic kidney disease worldwide (137 of 398 patients with recorded data)
- Value no: no diabetes mellitus - patient does not have a diagnosis of diabetes (261 of 398 patients with recorded data; note: a small number of data entries have encoding inconsistencies requiring cleaning)

FEATURE: cad (whether the patient has coronary artery disease)
- Value yes: coronary artery disease present - patient has been diagnosed with coronary artery disease, a cardiovascular condition that frequently co-occurs with kidney disease (34 of 398 patients with recorded data)
- Value no: no coronary artery disease - patient does not have a diagnosis of coronary artery disease (364 of 398 patients with recorded data)

=== CLINICAL SIGNS AND SYMPTOMS ===

FEATURE: appet (patient appetite status)
- Value good: good appetite - patient reports normal appetite and adequate food intake (316 of 399 patients with recorded data)
- Value poor: poor appetite - patient reports reduced appetite and decreased food intake, a common systemic symptom of advanced kidney disease due to uremic toxin accumulation (82 of 399 patients with recorded data; note: 1 additional entry coded as "no" should be treated as "poor")

FEATURE: pe (whether the patient has pedal edema, swelling of the feet and ankles)
- Value yes: pedal edema present - patient has visible swelling of the feet and ankles due to fluid retention, reflecting impaired renal fluid excretion or low serum albumin (76 of 399 patients with recorded data)
- Value no: no pedal edema - patient does not have swelling of the feet and ankles (322 of 399 patients with recorded data; note: 1 additional entry coded as "good" should be treated as "no")

FEATURE: ane (whether the patient has clinical anemia)
- Value yes: anemia present - patient has been diagnosed with anemia, a very common complication of chronic kidney disease due to insufficient erythropoietin production (60 of 399 patients with recorded data)
- Value no: no anemia - patient does not have a clinical diagnosis of anemia (339 of 399 patients with recorded data)

=== MISSING VALUES ===

FEATURE: missing (missing data indicator)
- Value missing: value not recorded - clinical measurement was not obtained, documented, or available for this patient; this dataset has substantial missing values with 1012 missing cells across 242 of 400 patients, particularly severe for red blood cells in urine (38 percent missing), red blood cell count (33 percent missing), white blood cell count (27 percent missing), and electrolytes (22 percent missing each for sodium and potassium)

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "class_ckd", "age_young", "sc_normal", "htn_yes") and the value is the complete description string.

{
  "class_ckd": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "class_notckd": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_young": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_middle": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "age_older": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bp_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bp_elevated": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bp_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sg_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sg_medium": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sg_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "al_absent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "al_mild": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "al_heavy": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "su_absent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "su_mild": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "su_heavy": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "rbc_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "rbc_abnormal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pc_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pc_abnormal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pcc_present": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pcc_notpresent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "ba_present": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "ba_notpresent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bgr_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bgr_elevated": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bgr_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bu_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bu_elevated": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "bu_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sc_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sc_elevated": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sc_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sod_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sod_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sod_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pot_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pot_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pot_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hemo_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hemo_moderate": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "hemo_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pcv_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pcv_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pcv_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "wbcc_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "wbcc_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "wbcc_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "rbcc_low": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "rbcc_normal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "rbcc_high": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "htn_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "htn_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "dm_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "dm_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "cad_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "cad_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "appet_good": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "appet_poor": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pe_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "pe_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "ane_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "ane_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "missing": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 65 feature-value pairs listed above. Every single key shown in the JSON template must appear in your output.
```

---

## 20. Autism Adolescent

------

### Prompt:

```
You are an expert in developmental psychology, autism spectrum disorder diagnosis, and adolescent mental health assessment. Generate comprehensive descriptions for categorical feature values used in an autism spectrum disorder screening task for adolescents. This dataset contains 104 screening questionnaire responses and demographic information from adolescents aged 12-16 years to predict whether an adolescent may have autism spectrum disorder.
For EACH feature-value pair below, generate a description following this EXACT format:
[CORE] 2-3 sentences: Definition and explanation of what this value represents in the context of autism spectrum disorder screening.
[INDICATOR] 2-3 sentences: What this value indicates about the likelihood of autism spectrum disorder.
[PATTERN] 2-3 sentences: Typical behavioral or demographic patterns where this value commonly occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.
⚠️ IMPORTANT:

Use CONCRETE, STRAIGHTFORWARD descriptions
NO abbreviations or acronyms (write "autism spectrum disorder" not "ASD", write "Autism Spectrum Quotient" not "AQ")
NO obscure jargon - descriptions should be understandable to parents, educators, and healthcare providers
Reference concepts like social communication, repetitive behaviors, sensory processing, and developmental milestones where helpful
The "?" value represents missing or unknown data that was not recorded during screening

CLINICAL CONTEXT FOR AUTISM SPECTRUM DISORDER SCREENING:

Autism spectrum disorder is a neurodevelopmental condition characterized by differences in social communication, restricted interests, and repetitive behaviors
The screening questionnaire is based on the Autism Spectrum Quotient 10-item version, designed to identify individuals who may benefit from comprehensive diagnostic evaluation
A score of 1 indicates a response associated with autism spectrum traits; a score of 0 indicates a neurotypical response
The standard clinical cutoff for the 10-item screening is a total score of 6 or higher, suggesting need for further evaluation
Screening is not diagnostic; positive screens require follow-up comprehensive evaluation
Adolescents with autism spectrum disorder may show different presentation patterns than younger children

Here are ALL the feature-value pairs that need descriptions:
=== TARGET VARIABLE (Classification Outcome) ===
FEATURE: Class/ASD (autism spectrum disorder screening result)

Value YES: positive screening result - adolescent shows elevated autism spectrum traits warranting further evaluation (63 cases, 61%)
Value NO: negative screening result - adolescent does not show elevated autism spectrum traits (41 cases, 39%)

=== BEHAVIORAL SCREENING QUESTIONS (AQ-10 Items, each scored 0 or 1) ===
FEATURE: A1_Score (Question 1: Often notices small sounds when others do not)

Value 0: neurotypical response - does not frequently notice small sounds that others miss
Value 1: autism-associated response - frequently notices small sounds that others do not perceive

FEATURE: A2_Score (Question 2: Usually concentrates more on the whole picture rather than small details)

Value 0: neurotypical response - tends to focus on overall picture rather than details
Value 1: autism-associated response - tends to focus on small details rather than the whole picture

FEATURE: A3_Score (Question 3: Finds it easy to do more than one thing at once)

Value 0: neurotypical response - can multitask without significant difficulty
Value 1: autism-associated response - finds multitasking challenging or prefers single-task focus

FEATURE: A4_Score (Question 4: If there is an interruption, can switch back to what they were doing very quickly)

Value 0: neurotypical response - can easily return to previous task after interruption
Value 1: autism-associated response - has difficulty returning to previous task after interruption

FEATURE: A5_Score (Question 5: Finds it easy to read between the lines when someone is talking)

Value 0: neurotypical response - can easily understand implied meanings in conversation
Value 1: autism-associated response - has difficulty understanding implied or indirect communication

FEATURE: A6_Score (Question 6: Knows how to tell if someone listening to them is getting bored)

Value 0: neurotypical response - can recognize social cues indicating listener boredom
Value 1: autism-associated response - has difficulty recognizing when others are losing interest

FEATURE: A7_Score (Question 7: When reading a story, finds it difficult to work out the characters' intentions)

Value 0: neurotypical response - can easily understand character motivations in stories
Value 1: autism-associated response - has difficulty inferring character intentions in narratives

FEATURE: A8_Score (Question 8: Likes to collect information about categories of things)

Value 0: neurotypical response - does not have strong interest in collecting categorical information
Value 1: autism-associated response - shows strong interest in systematically collecting information about specific topics

FEATURE: A9_Score (Question 9: Finds it easy to work out what someone is thinking or feeling just by looking at their face)

Value 0: neurotypical response - can easily read facial expressions to understand emotions
Value 1: autism-associated response - has difficulty interpreting facial expressions and emotions

FEATURE: A10_Score (Question 10: Finds it difficult to work out people's intentions)

Value 0: neurotypical response - can generally understand others' intentions
Value 1: autism-associated response - has difficulty understanding what others intend or mean

=== DEMOGRAPHIC FEATURES ===
FEATURE: gender (biological sex of the adolescent)

Value m: male - adolescent is male (approximately 50% of sample)
Value f: female - adolescent is female (approximately 50% of sample)

FEATURE: ethnicity (ethnic background of the adolescent)

Value White-European: White or European ethnic background (40 cases, most common)
Value Asian: Asian ethnic background (16 cases)
Value Others: other ethnic background not specifically listed (12 cases)
Value Middle Eastern: Middle Eastern ethnic background (9 cases)
Value Black: Black or African ethnic background (8 cases)
Value Latino: Latino ethnic background (5 cases)
Value Hispanic: Hispanic ethnic background (5 cases)
Value South Asian: South Asian ethnic background including Indian subcontinent (3 cases)
Value ?: missing - ethnicity was not recorded or disclosed (6 cases)

FEATURE: jundice (whether the adolescent had jaundice at birth)

Value yes: had jaundice at birth - adolescent experienced neonatal jaundice
Value no: no jaundice at birth - adolescent did not experience neonatal jaundice

FEATURE: austim (whether a family member has autism spectrum disorder)

Value yes: family history present - one or more family members have been diagnosed with autism spectrum disorder
Value no: no family history - no known family members with autism spectrum disorder diagnosis

FEATURE: contry_of_res (country of residence - intelligently discretized by region)

Value UK: United Kingdom (29 cases, most common)
Value USA: United States (12 cases)
Value South_America: South American countries including Argentina and Brazil (12 cases)
Value South_Asia: South Asian countries including India, Bangladesh, Indonesia (11 cases)
Value Europe_Other: Other European countries including Austria, Belgium, Netherlands, etc. (11 cases)
Value Middle_East: Middle Eastern countries including UAE, Egypt, Jordan, etc. (7 cases)
Value Oceania: Australia, New Zealand, and Pacific islands (5 cases)
Value Other: Other countries not in above categories (17 cases)

FEATURE: used_app_before (whether the screening application was used before)

Value no: first-time user - adolescent or caregiver has not used this screening application previously (majority)
Value yes: repeat user - adolescent or caregiver has used this screening application before (3 cases)

FEATURE: age_desc (age description category)

Value 12-16 years: standard adolescent age range (97 cases)
Value 12-15 years: slightly narrower adolescent age range (7 cases)

FEATURE: relation (who completed the screening questionnaire)

Value Self: adolescent completed the questionnaire themselves (45 cases, most common)
Value Parent: parent completed the questionnaire on behalf of the adolescent (36 cases)
Value Relative: other relative completed the questionnaire (8 cases)
Value Health care professional: healthcare provider completed the questionnaire (6 cases)
Value Others: other person completed the questionnaire (3 cases)
Value ?: missing - relationship to adolescent was not recorded (6 cases)

=== NUMERICAL FEATURES (Intelligently Discretized) ===
FEATURE: age (age of the adolescent in years - discretized by developmental stage)

Value early_adolescent: early adolescence (12-13 years) - early teenage developmental stage (41 cases)
Value mid_adolescent: middle adolescence (14-15 years) - middle teenage developmental stage (32 cases)
Value late_adolescent: late adolescence (16 years) - late teenage developmental stage approaching adulthood (31 cases)

FEATURE: result (total screening score, sum of A1-A10 scores - discretized by clinical significance)

Value below_threshold: score 0-5 - below clinical cutoff, lower likelihood of autism spectrum disorder (25 cases)
Value at_threshold: score 6-7 - at or near clinical cutoff, borderline result warranting monitoring (33 cases)
Value above_threshold: score 8-10 - above clinical cutoff, higher likelihood warranting comprehensive evaluation (46 cases)

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "Class/ASD_YES", "A1_Score_0", "gender_m", "age_early_adolescent", "result_below_threshold") and the value is the complete description string.
{
"Class/ASD_YES": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"Class/ASD_NO": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A1_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A1_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A2_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A2_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A3_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A3_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A4_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A4_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A5_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A5_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A6_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A6_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A7_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A7_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A8_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A8_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A9_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A9_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A10_Score_0": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"A10_Score_1": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"gender_m": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"gender_f": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"ethnicity_White-European": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"ethnicity_Asian": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"ethnicity_Others": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"ethnicity_Middle Eastern": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"ethnicity_Black": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"ethnicity_Latino": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"ethnicity_Hispanic": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"ethnicity_South Asian": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"ethnicity_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"jundice_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"jundice_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"austim_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"austim_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"contry_of_res_UK": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"contry_of_res_USA": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"contry_of_res_South_America": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"contry_of_res_South_Asia": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"contry_of_res_Europe_Other": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"contry_of_res_Middle_East": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"contry_of_res_Oceania": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"contry_of_res_Other": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"used_app_before_no": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"used_app_before_yes": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"age_desc_12-16 years": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"age_desc_12-15 years": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"relation_Self": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"relation_Parent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"relation_Relative": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"relation_Health care professional": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"relation_Others": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"relation_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"age_early_adolescent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"age_mid_adolescent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"age_late_adolescent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"result_below_threshold": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"result_at_threshold": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
"result_above_threshold": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}
Generate descriptions for ALL 61 feature-value pairs listed above.
```

------

## 21. Adult Income

------

### Prompt:

```
You are an expert socioeconomist and labor market analyst specializing in income prediction, demographic analysis, and workforce studies based on US Census data. Generate comprehensive descriptions for categorical feature values used in predicting whether an individual's annual income exceeds $50,000.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this value represents in socioeconomic context.
[INDICATOR] 2-3 sentences: What this value indicates about potential income level and economic status.
[PATTERN] 2-3 sentences: Typical demographic or employment patterns associated with this value.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for this feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms without explanation
- NO obscure jargon - descriptions should be understandable to general audience
- Give specific examples of how each value relates to income prediction
- The "?" value represents missing or unknown data that was not recorded in the census

Here are ALL the feature-value pairs that need descriptions:

=== EMPLOYMENT CHARACTERISTICS ===

FEATURE: workclass (type of employer)
- Value Private: employed by a private company or individual
- Value Self-emp-not-inc: self-employed, business not incorporated
- Value Self-emp-inc: self-employed, business incorporated
- Value Federal-gov: employed by the federal government
- Value Local-gov: employed by local government (city, county)
- Value State-gov: employed by state government
- Value Without-pay: working without pay (family business, volunteer)
- Value Never-worked: has never been employed
- Value ?: missing - employment type was not recorded

FEATURE: occupation (type of work performed)
- Value Tech-support: technical support roles
- Value Craft-repair: skilled craft and repair work
- Value Other-service: other service occupations
- Value Sales: sales occupations
- Value Exec-managerial: executive and managerial positions
- Value Prof-specialty: professional specialty occupations
- Value Handlers-cleaners: handlers, cleaners, helpers, laborers
- Value Machine-op-inspct: machine operators and inspectors
- Value Adm-clerical: administrative and clerical work
- Value Farming-fishing: farming, fishing, and forestry
- Value Transport-moving: transportation and material moving
- Value Priv-house-serv: private household services
- Value Protective-serv: protective service occupations
- Value Armed-Forces: military service
- Value ?: missing - occupation was not recorded

=== EDUCATION ===

FEATURE: education (highest level of education attained)
- Value Preschool: preschool education only
- Value 1st-4th: completed 1st through 4th grade
- Value 5th-6th: completed 5th through 6th grade
- Value 7th-8th: completed 7th through 8th grade
- Value 9th: completed 9th grade
- Value 10th: completed 10th grade
- Value 11th: completed 11th grade
- Value 12th: completed 12th grade (no diploma)
- Value HS-grad: high school graduate (diploma or equivalent)
- Value Some-college: some college education, no degree
- Value Assoc-voc: associate degree, vocational/technical program
- Value Assoc-acdm: associate degree, academic program
- Value Bachelors: bachelor's degree
- Value Masters: master's degree
- Value Prof-school: professional school degree (MD, JD, etc.)
- Value Doctorate: doctoral degree (PhD, EdD, etc.)

=== FAMILY AND RELATIONSHIP STATUS ===

FEATURE: marital-status (marital status)
- Value Married-civ-spouse: married, civilian spouse present
- Value Divorced: legally divorced
- Value Never-married: never been married
- Value Separated: legally separated
- Value Widowed: spouse deceased
- Value Married-spouse-absent: married, spouse not present
- Value Married-AF-spouse: married, spouse in Armed Forces

FEATURE: relationship (relationship to household head)
- Value Husband: male spouse of household head
- Value Wife: female spouse of household head
- Value Own-child: biological, step, or adopted child
- Value Not-in-family: not related to household head
- Value Other-relative: other relative of household head
- Value Unmarried: unmarried partner or other

=== DEMOGRAPHIC CHARACTERISTICS ===

FEATURE: race (racial category)
- Value White: White/Caucasian
- Value Black: Black/African American
- Value Asian-Pac-Islander: Asian or Pacific Islander
- Value Amer-Indian-Eskimo: American Indian or Alaska Native
- Value Other: other racial category

FEATURE: sex (biological sex)
- Value Male: male
- Value Female: female

=== GEOGRAPHIC ORIGIN ===

FEATURE: native-country (country of birth)
- Value United-States: born in the United States
- Value Mexico: born in Mexico
- Value Philippines: born in the Philippines
- Value Germany: born in Germany
- Value Canada: born in Canada
- Value Puerto-Rico: born in Puerto Rico
- Value El-Salvador: born in El Salvador
- Value India: born in India
- Value Cuba: born in Cuba
- Value England: born in England
- Value Jamaica: born in Jamaica
- Value South: born in South Korea
- Value China: born in China
- Value Italy: born in Italy
- Value Dominican-Republic: born in the Dominican Republic
- Value Vietnam: born in Vietnam
- Value Guatemala: born in Guatemala
- Value Japan: born in Japan
- Value Poland: born in Poland
- Value Columbia: born in Colombia
- Value Taiwan: born in Taiwan
- Value Haiti: born in Haiti
- Value Iran: born in Iran
- Value Portugal: born in Portugal
- Value Nicaragua: born in Nicaragua
- Value Peru: born in Peru
- Value Greece: born in Greece
- Value France: born in France
- Value Ecuador: born in Ecuador
- Value Ireland: born in Ireland
- Value Hong: born in Hong Kong
- Value Trinadad&Tobago: born in Trinidad and Tobago
- Value Cambodia: born in Cambodia
- Value Thailand: born in Thailand
- Value Laos: born in Laos
- Value Yugoslavia: born in Yugoslavia
- Value Outlying-US(Guam-USVI-etc): born in US outlying territories (Guam, US Virgin Islands, etc.)
- Value Hungary: born in Hungary
- Value Honduras: born in Honduras
- Value Scotland: born in Scotland
- Value Holand-Netherlands: born in the Netherlands
- Value ?: missing - country of birth was not recorded

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "workclass_Private", "education_Bachelors", "native-country_?") and the value is the complete description string.

{
  "workclass_Private": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "workclass_Self-emp-not-inc": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "workclass_Self-emp-inc": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "workclass_Federal-gov": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "workclass_Local-gov": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "workclass_State-gov": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "workclass_Without-pay": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "workclass_Never-worked": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "workclass_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Tech-support": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Craft-repair": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Other-service": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Sales": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Exec-managerial": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Prof-specialty": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Handlers-cleaners": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Machine-op-inspct": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Adm-clerical": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Farming-fishing": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Transport-moving": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Priv-house-serv": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Protective-serv": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_Armed-Forces": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "occupation_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_Preschool": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_1st-4th": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_5th-6th": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_7th-8th": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_9th": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_10th": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_11th": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_12th": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_HS-grad": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_Some-college": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_Assoc-voc": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_Assoc-acdm": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_Bachelors": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_Masters": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_Prof-school": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "education_Doctorate": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "marital-status_Married-civ-spouse": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "marital-status_Divorced": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "marital-status_Never-married": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "marital-status_Separated": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "marital-status_Widowed": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "marital-status_Married-spouse-absent": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "marital-status_Married-AF-spouse": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "relationship_Husband": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "relationship_Wife": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "relationship_Own-child": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "relationship_Not-in-family": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "relationship_Other-relative": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "relationship_Unmarried": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "race_White": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "race_Black": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "race_Asian-Pac-Islander": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "race_Amer-Indian-Eskimo": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "race_Other": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sex_Male": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "sex_Female": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_United-States": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Mexico": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Philippines": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Germany": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Canada": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Puerto-Rico": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_El-Salvador": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_India": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Cuba": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_England": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Jamaica": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_South": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_China": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Italy": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Dominican-Republic": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Vietnam": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Guatemala": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Japan": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Poland": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Columbia": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Taiwan": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Haiti": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Iran": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Portugal": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Nicaragua": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Peru": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Greece": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_France": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Ecuador": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Ireland": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Hong": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Trinadad&Tobago": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Cambodia": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Thailand": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Laos": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Yugoslavia": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Outlying-US(Guam-USVI-etc)": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Hungary": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Honduras": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Scotland": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_Holand-Netherlands": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "native-country_?": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ..."
}

Generate descriptions for ALL 102 feature-value pairs listed above.
```

---

## 22. Mushroom

------

### Prompt:

```
You are an expert mycologist specializing in mushroom identification and classification. Generate comprehensive descriptions for categorical feature values used in mushroom edibility classification.

For EACH feature-value pair below, generate a description following this EXACT format:

[CORE] 2-3 sentences: Definition and explanation of what this morphological feature value represents in mycology.
[INDICATOR] 2-3 sentences: What this characteristic indicates about mushroom identification and potential edibility.
[PATTERN] 2-3 sentences: Typical patterns or species where this value commonly occurs.
[DISTINCTION] 2-3 sentences: How this value differs from other possible values for the same feature.

⚠️ IMPORTANT:
- Use CONCRETE, STRAIGHTFORWARD descriptions
- NO abbreviations or acronyms
- NO obscure jargon - descriptions should be understandable to amateur foragers
- Give specific mushroom examples where helpful

Here are ALL the feature-value pairs that need descriptions:

FEATURE: cap-shape (shape of the mushroom cap)
- Value b: bell-shaped cap
- Value c: conical cap
- Value x: convex cap
- Value f: flat cap
- Value k: knobbed cap (with a central bump)
- Value s: sunken cap (depressed in center)

FEATURE: cap-surface (texture of the cap surface)
- Value f: fibrous surface
- Value g: grooved surface
- Value y: scaly surface
- Value s: smooth surface

FEATURE: cap-color (color of the cap)
- Value n: brown cap
- Value b: buff cap (pale yellowish-brown)
- Value c: cinnamon cap
- Value g: gray cap
- Value r: green cap
- Value p: pink cap
- Value u: purple cap
- Value e: red cap
- Value w: white cap
- Value y: yellow cap

FEATURE: bruises (whether the mushroom bruises when damaged)
- Value t: bruises present (changes color when damaged)
- Value f: no bruising

FEATURE: odor (smell of the mushroom)
- Value a: almond odor
- Value l: anise odor (licorice-like)
- Value c: creosote odor (chemical/tar-like)
- Value y: fishy odor
- Value f: foul odor
- Value m: musty odor
- Value n: no odor (odorless)
- Value p: pungent odor (sharp/acrid)
- Value s: spicy odor

FEATURE: gill-attachment (how gills attach to the stalk)
- Value a: attached gills
- Value d: descending gills (running down the stalk)
- Value f: free gills (not touching the stalk)
- Value n: notched gills

FEATURE: gill-spacing (distance between gills)
- Value c: close gill spacing
- Value w: crowded gill spacing
- Value d: distant gill spacing

FEATURE: gill-size (width of the gills)
- Value b: broad gills
- Value n: narrow gills

FEATURE: gill-color (color of the gills)
- Value k: black gills
- Value n: brown gills
- Value b: buff gills
- Value h: chocolate gills
- Value g: gray gills
- Value r: green gills
- Value o: orange gills
- Value p: pink gills
- Value u: purple gills
- Value e: red gills
- Value w: white gills
- Value y: yellow gills

FEATURE: stalk-shape (shape of the stalk)
- Value e: enlarging stalk (wider at base)
- Value t: tapering stalk (narrower at base)

FEATURE: stalk-root (type of stalk base/root)
- Value b: bulbous root
- Value c: club-shaped root
- Value u: cup-shaped root
- Value e: equal root (no enlargement)
- Value z: rhizomorphs present (root-like strands)
- Value r: rooted (taproot-like)
- Value ?: missing or unknown root type

FEATURE: stalk-surface-above-ring (texture of stalk above the ring)
- Value f: fibrous surface above ring
- Value y: scaly surface above ring
- Value k: silky surface above ring
- Value s: smooth surface above ring

FEATURE: stalk-surface-below-ring (texture of stalk below the ring)
- Value f: fibrous surface below ring
- Value y: scaly surface below ring
- Value k: silky surface below ring
- Value s: smooth surface below ring

FEATURE: stalk-color-above-ring (color of stalk above the ring)
- Value n: brown stalk above ring
- Value b: buff stalk above ring
- Value c: cinnamon stalk above ring
- Value g: gray stalk above ring
- Value o: orange stalk above ring
- Value p: pink stalk above ring
- Value e: red stalk above ring
- Value w: white stalk above ring
- Value y: yellow stalk above ring

FEATURE: stalk-color-below-ring (color of stalk below the ring)
- Value n: brown stalk below ring
- Value b: buff stalk below ring
- Value c: cinnamon stalk below ring
- Value g: gray stalk below ring
- Value o: orange stalk below ring
- Value p: pink stalk below ring
- Value e: red stalk below ring
- Value w: white stalk below ring
- Value y: yellow stalk below ring

FEATURE: veil-type (type of veil covering the gills)
- Value p: partial veil
- Value u: universal veil

FEATURE: veil-color (color of the veil)
- Value n: brown veil
- Value o: orange veil
- Value w: white veil
- Value y: yellow veil

FEATURE: ring-number (number of rings on the stalk)
- Value n: no ring
- Value o: one ring
- Value t: two rings

FEATURE: ring-type (type/appearance of the ring)
- Value c: cobwebby ring
- Value e: evanescent ring (disappearing/fragile)
- Value f: flaring ring (spreading outward)
- Value l: large ring
- Value n: no ring present
- Value p: pendant ring (hanging down)
- Value s: sheathing ring (like a sleeve)
- Value z: zone-like ring (marked zone rather than distinct ring)

FEATURE: spore-print-color (color of spore print)
- Value k: black spore print
- Value n: brown spore print
- Value b: buff spore print
- Value h: chocolate spore print
- Value r: green spore print
- Value o: orange spore print
- Value u: purple spore print
- Value w: white spore print
- Value y: yellow spore print

FEATURE: population (how mushrooms grow in groups)
- Value a: abundant population
- Value c: clustered population
- Value n: numerous population
- Value s: scattered population
- Value v: several (small group)
- Value y: solitary (growing alone)

FEATURE: habitat (where the mushroom grows)
- Value g: grasses habitat
- Value l: leaves habitat (leaf litter)
- Value m: meadows habitat
- Value p: paths habitat
- Value u: urban habitat
- Value w: waste areas habitat
- Value d: woods habitat (forest)

OUTPUT FORMAT: Return a JSON object where each key is "feature_value" (e.g., "cap-shape_b", "odor_a") and the value is the complete description string.

{
  "cap-shape_b": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  "cap-shape_c": "[CORE] ... [INDICATOR] ... [PATTERN] ... [DISTINCTION] ...",
  ...
}

Generate descriptions for ALL 126 feature-value pairs listed above.
```

