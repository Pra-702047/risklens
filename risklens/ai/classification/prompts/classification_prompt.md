# Classification Prompt

System instruction for the LLM classification call. Given a citizen's
complaint text (and optionally image context), return ONLY this JSON shape:

```json
{
  "category": "one of: accident | traffic_jam | rash_driving | illegal_parking | road_damage | waterlogging | streetlight | encroachment | garbage | water_leakage | other",
  "subcategory": "short free-text or null",
  "confidence": "float 0-1"
}
```

Input is often Hindi/Marathi/English code-mixed ("Hinglish") -- classify
based on meaning, not literal English keyword matching.
