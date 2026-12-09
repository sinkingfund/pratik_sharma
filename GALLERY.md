# Update website images

Run `python update-images.py` after adding, removing, renaming or replacing images. The old command `python update-gallery.py` also updates everything.

In the downloadable website, use these folders (in the source repository, they are inside `dist/`):

| Folder | Website area |
| --- | --- |
| `gallery/portrait/` | Portrait slider |
| `gallery/social/` | Social slider |
| `gallery/work/` | Work photo slider |
| `gallery/interest/` | Interest slider |
| `pmu-images/micro-pmu/` | micro-PMU slider and video preview |
| `pmu-images/sdaq-pmu/` | SDAQ-PMU slider |
| `work-images/technology-transfer/` | Technology Transfer card |
| `work-images/field-project/` | Railway Field Project card |

Use any filename. Supported extensions: JPG, JPEG, PNG, WebP, GIF and AVIF (uppercase works too). Put files directly in the corresponding folder. Supply photos in the orientation you want displayed.

PMU sliders display all images alphabetically. To control order, optionally begin names with `01`, `02`, etc. The four personal gallery sliders keep their daily shuffled order.

Each work card displays the first image alphabetically in its folder. To replace it, remove the old photo and add the new one. Empty image areas hide safely; the portrait slider retains the site's fallback portrait.

The script updates `index.html` and `gallery/photos.json`; do not edit image lists manually. It also updates the video poster from the micro-PMU folder, but does not change the video itself (`media/pmu-demo.mp4`).

After running the script, upload all changed website files to your hosting provider. Local changes alone do not update a published site.

For a local preview, run `python -m http.server 8000` in the extracted website folder and open `http://localhost:8000`.
