# Publishing on GitHub Pages

1. Sign in to GitHub and create a **new public repository**.
2. Give the repository a name, such as `shipment-summary`.
3. Upload these five files to the **top level** of the repository:
   - `index.html`
   - `shipment_summary.py`
   - `orders.csv`
   - `README.md`
   - `PUBLISHING.md`
4. Open the repository's **Settings** tab.
5. In the left menu, open **Pages**.
6. Under **Build and deployment**, choose **Deploy from a branch**.
7. Set the branch to **main**.
8. Set the folder to **/ (root)**.
9. Click **Save**.
10. Wait for GitHub Pages to publish the site. Return to the Pages section and open the website link shown there.

## Troubleshooting

### A file cannot be found

Check that `index.html`, `shipment_summary.py`, and `orders.csv` are all uploaded to the same top-level folder. Check the spelling and capitalization of each filename. GitHub Pages filenames are case-sensitive.

### My changes do not appear yet

Make sure you saved and committed the updated file to the `main` branch. Wait a short time for GitHub Pages to rebuild, then refresh the page. You can also try a hard refresh or open the page in a private browser window.
