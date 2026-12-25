# Polina Kurdiuk · Photography

## MacBook quick reference

Open **Manager.html** in desktop Chrome and choose your project folder. Make changes in the same folder GitHub Desktop uses. You never need to edit the code.

| To change | What to do |
| --- | --- |
| Email and Instagram beneath your name | Open **About & contact**, edit Email or Social profile links and click **Save profile**. |
| Bio or portrait on About | Use the same panel and click **Save profile**. |
| Collections | Choose **New collection**, enter the title and date, click **Create folder**, then drop your photographs into the dashed area. |
| Collection thumbnail | Select the collection and click **Cover** under the picture you want. This saves automatically. The grid crops to a near-square frame, so choose a subject near the centre. |
| Large homepage photo | Choose **Home** under a photo in any collection. This is independent of Cover. |
| Photo order | Use the left and right arrows under a photo. |
| Collection name or date | Rename the folder inside photos in Finder, keeping YYYY-MM-DD at the start. Reopen the manager and reselect Home if needed. |

For large archives, use the manager to import in batches. Each project copy is a compressed JPEG up to 3,200 pixels on the long side. GitHub Actions creates responsive WebP versions up to 360, 800, 1,440 and 2,560 pixels wide. The browser chooses a size for the screen. Gallery pages initially show 24 pictures. The exact storage per picture depends on detail and dimensions. Check the Pages output size in Actions after each batch.

## Review privately

Unzip the project, open **_site**, and double-click **index.html**. Keep that folder together. This is a frozen review copy. Its six AI-generated sample images and invented collection titles illustrate the layout only. The portrait space is intentionally blank. Your supplied biography and contact details are included.

The first real collection replaces the entire demo. The publication build refuses to deploy the sample gallery, an empty collection or a missing profile or portrait. No public upload is needed to review this draft.

## Prepare your Mac

1. Install GitHub Desktop and desktop Google Chrome. Sign in to GitHub Desktop. Use **File → Clone Repository** to clone paulinnekk/polinakurdiuk, then **Repository → Show in Finder**. Keep a separate backup of your original archive.
2. If the clone already contains Manager.html, use that copy. If you received the source ZIP and the clone only has the old README, copy the contents of the unzipped project into the clone, including the hidden **.github** folder and **.gitignore** file. Press Command–Shift–period in Finder to see hidden items. Keep the clone’s own .git folder. Check for .github/workflows/pages.yml in GitHub Desktop’s Changes list.
3. Work on your local copy until ready. **A public GitHub repository exposes all pushed files and their history, even before Pages goes live.** Only add photos and information you intend to share. Never put raw originals or private notes in this folder.

## Add photographs without coding

1. In Finder, right-click **Manager.html → Open With → Google Chrome**. Choose **Choose project folder**, select the cloned folder containing Manager.html and build.py, and allow local file edits. The manager works locally without an account or server. Safari does not support the folder picker.
2. Expand **About & contact**. Review your prefilled text, select a portrait, and click **Save profile**. Use complete https links, one per line.
3. Select **New collection**, choose a date, enter a title and click **Create folder**. Drop a batch of JPEG, WebP or PNG photographs onto the dashed area. Export HEIC or RAW photographs as sRGB JPEGs first. Wait for the saved count. The manager creates new sRGB JPEG copies up to 3,200 pixels on the long side, with orientation applied and original metadata removed. It leaves source files alone.
4. Use the arrows to move a picture, **Cover** to select the collection thumbnail and **Home** to choose one large homepage photograph across all collections. Changes save immediately. If no valid choice exists, the newest collection’s cover appears. Reselect Home after renaming its folder. A white band covers the middle of the homepage photograph. The image crops to fill the screen, so check both portrait and landscape framing.
5. **Remove** permanently deletes the selected project copy after confirmation. Delete an empty collection folder in Finder. To change the title or date, rename the folder in Finder and reopen the project in the manager. This changes that collection’s URL. Avoid simultaneous Finder and manager edits.

### Finder alone

Under **photos**, make a folder like **2026-05-17 Lisbon**. Use a full date, a space, then the title. Add web-ready metadata-free copies directly inside the folder. No nested folders. Use 001.jpg, 002.jpg and so on for alphabetical order. The first photo becomes the default cover. After manager edits, the manager’s saved order takes precedence and new filenames follow it. Reopen the manager after renaming individual files to check selections. Leave layout.json alone.

Finder bypasses the local optimization step. Export resized copies without location information before adding them. GitHub receives these files as-is even though the website build strips metadata. GitHub blocks individual files above 100 MiB.

## Publish only when ready

1. For free GitHub Pages use a public repository. Check **Settings → Pages → Build and deployment** on GitHub and choose **GitHub Actions** as the source. Ensure Actions is enabled.
2. Review the files in GitHub Desktop. Confirm you have permission to share them, including the contact details. On **main**, enter a summary such as “Add Lisbon photographs”, click **Commit to main**, then **Push origin**. If you work on another branch, merge it into main when ready.
3. Open **Actions → Portfolio** on GitHub. Wait for the green check, then follow the website link in **Settings → Pages**. The expected address is https://paulinnekk.github.io/polinakurdiuk/ once deployed. Each later push to main rebuilds and deploys automatically. The bundled _site review copy is ignored and does not update when you push.
4. If a run fails, click the failed step. Check folder dates, empty folders, photo formats, profile, portrait and Pages settings. Fix locally and push again. For a settings-only fix use **Re-run jobs**.

The build reports total published megabytes in the Actions log, warns at 800 MB and stops at 1,000 MB. Reduce the number or size of photos if needed. Git history also grows with replaced files. Keep the full archive separately. Pages serves only generated files, never the manager. No token, database or hosting subscription is needed.

## Technical notes

Python 3.12 and Pillow build a portable _site directory. Run `python build.py` for a local build or `python build.py --publish` for the guarded build. All site URLs are relative. WebP variants use widths up to 360, 800, 1440 and 2560 pixels without upscaling. Tagged inputs are converted to sRGB. The homepage and covers use cropped frames. Gallery and lightbox preserve the full photograph. Open collections through the featured image or index. Inside a collection, click a photo, swipe or use arrows, then press Escape or ×.

For developer checks install Playwright and Chromium. Run `python tests/collection.py` for an isolated publication build. With the demo built, serve the repository locally using `python -m http.server 8188 --bind 127.0.0.1` and run `python tests/browser.py` and `python tests/manager.py`. These checks use Linux Chromium at /usr/bin/chromium and browser-private test storage.
