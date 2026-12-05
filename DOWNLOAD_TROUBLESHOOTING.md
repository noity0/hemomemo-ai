# Hemomemo Ultra-People v5.2.0 - Download Troubleshooting

The full package is published in **two formats** on the GitHub release
`v5.2.0-people`:

- **7z Ultra:** `HemomemoUltra-People-v5.2.0.7z` — one complete file (~2 GB).
- **WinRAR:** `HemomemoUltra-People-v5.2.0.part1.rar` +
  `HemomemoUltra-People-v5.2.0.part2.rar` — **both parts required**; extract
  part1 and the tool combines them automatically.

Release page:
https://github.com/noity0/hemomemo-ai/releases/tag/v5.2.0-people

## Download interrupted or failed

1. Check your internet connection and free disk space (at least 7 GB).
2. Try the download again in a few minutes, or use a download manager that
   supports resume (IDM, Free Download Manager).
3. Use the GitHub release page and download from the **Assets** section:
   https://github.com/noity0/hemomemo-ai/releases/tag/v5.2.0-people
4. If a file is incomplete, delete it and download again. A partial `.7z` or
   `.rar` part cannot be repaired.

## WinRAR says "part2.rar not found" or "archive is incomplete"

- Both `part1.rar` and `part2.rar` must be in the **same folder**.
- Do not rename either part. WinRAR finds part2 by its exact name.
- Download part2 again if its size does not match the release page.
- Extract **only part1.rar**; do not double-click part2 separately.
- 7-Zip can also extract the parts if WinRAR is unavailable.

## "Corrupted file" or "Cannot open archive"

- The 7z file is **~2 GB**, not 600 MB. A much smaller file is a partial
  download.
- `.7z` opens with 7-Zip (free): https://www.7-zip.org/ — or with WinRAR
  (tested). Windows built-in extraction does not open `.7z`.
- `.rar` parts open with WinRAR or 7-Zip.
- Verify the files:

```powershell
Get-FileHash .\HemomemoUltra-People-v5.2.0.7z -Algorithm SHA256
7z t .\HemomemoUltra-People-v5.2.0.7z

Get-FileHash .\HemomemoUltra-People-v5.2.0.part1.rar -Algorithm SHA256
Get-FileHash .\HemomemoUltra-People-v5.2.0.part2.rar -Algorithm SHA256
rar t .\HemomemoUltra-People-v5.2.0.part1.rar
```

`7z t` must report **Everything is Ok**; `rar t` must report **All OK**.
Compare each SHA-256 with the release page. If a value does not match,
download that file again.

## Not enough disk space

The archive/parts total ~2 GB and the extracted folder is ~2.49 GiB
(906 files). Keep at least **7 GB free** during extraction. After a successful
extraction you can delete the archive/parts if you need the space back.

## SmartScreen or antivirus warning

The app is not signed by a commercial certificate store, so Windows SmartScreen
may show a warning. Choose **More info → Run anyway** only if the SHA-256 of
the downloaded archive/parts matches the release page. Keep
`security\integrity.json` and the rest of the extracted folder together with
the EXE.

## The app does not start

- Make sure `Hemomemo-Ultra-People.exe` is in the extracted folder next to
  `knowledge\`, `digitalbrain\`, `model\`, `data\` and `security\`.
- Run the self-tests from a terminal to see a clear result:
  `.\Hemomemo-Ultra-People.exe --selftest-server`
- First start can take up to a minute while the local model loads.
- No internet connection is required.

## API server

The server is **OFF** at startup. Open the API page in the app and press
**Server ON** to start `127.0.0.1:8790`; press **Server OFF** to stop it.
