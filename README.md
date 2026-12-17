# Borujerd 3D city

Real-scale 3D model of Borujerd (OSM streets, SRTM terrain, 32 modelled landmarks, procedural houses), Blender 4.3 / Cycles.
The video is rendered on GitHub Actions: **Actions → Render Borujerd video → Run workflow**. Finished videos appear under **Releases**.

- `blend/` : the .blend split into 90 MB parts (joined by the workflow, checked with sha256)
- `scripts/gh_render.py` : headless frame-range render
- Photo facades use reference photos from flytoday.ir and the BorujerdCity Facebook page (photographers Behnam Amiri, Ebrahim Rahimi); credit to their owners.
