import os

ENTRY = """Black Opium-inspired kitchen perfume, 30g spray
Weigh (0.01g scale, clean glass):
Perfumer's alcohol 95% 24.00g
Coffee CO2 extract 1.10g
Vanillin 0.70g
Jasmine absolute 0.80g
Orange blossom absolute 0.70g
Pear ester (ethyl decadienoate) 0.15g
Pink pepper oil 0.35g
Patchouli oil 0.90g
Cedarwood oil 1.30g
Total 30.00g, about 20% fragrance.
1. Stand alcohol in warm water (never flame), stir in vanillin till dissolved, cool.
2. Add patchouli, cedarwood, coffee; swirl. Add jasmine, orange blossom, then pink pepper, pear ester. Stir 1 minute.
3. Pour into dark glass spray bottle, seal, label date/ingredients.
4. Macerate 2 weeks cool/dark, shake gently daily week 1; cure 2 more weeks undisturbed. Coffee-filter only if cloudy.
Safety: flammable; keep from heat, eyes, children, broken skin; never ingest. Check supplier IFRA skin limits, lower any ingredient above its limit. Patch-test one drop inside elbow 24h; stop if red, itchy, burning."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
