# One Piece PDFs

Downloads One Piece Manga chapters from `w045.1piecemanga.com`.

## Instructions to run

First set the start and end chapters in the `config.json` file. Then run the following to start downloading the chapters:

```
python image_scraper.py
```

This will download the images each page of the chapters in the `downloaded_images` directory with subdirectories for each chapter.

To convert each chapter into a own PDF run the following:

```
python images_to_pdfs.py
```

This will combine the images downloaded for each chapter in the `downloaded_images` directory and save a pdf in the `pdf_output` directory.