import os
from pathlib import Path

ENTRY = """Brown-Butter Omelette

3 large eggs, 1 tbsp butter, 1 tbsp creme fraiche, 30g Gruyere grated, 1 tbsp chives, salt and pepper.

Beat the eggs with creme fraiche, salt and pepper. Heat a small pan on medium for 20 seconds. Add the butter; swirl until foamy and nutty brown, about 45 seconds. Pour in the eggs and stir gently for 20 seconds, scraping soft curds from the edges. Turn to low and leave still for 30 seconds to set. Scatter Gruyere and chives over one half, fold in half and slide onto a warm plate. Serve at once, the centre still creamy and soft.

Variations: (1) Mushroom and thyme: fry 60g sliced mushrooms in the butter first. (2) Smoked salmon and dill: lay 40g salmon and dill on the eggs before folding.

Tips: (1) Keep the heat gentle; high heat makes rubbery eggs. (2) Take it off the heat while the top still looks slightly wet; leftover heat finishes it. (3) The pan must be truly hot before the eggs go in; never press down."""

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(len(ENTRY))
