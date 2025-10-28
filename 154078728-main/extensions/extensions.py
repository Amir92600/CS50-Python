file_name = input("Saisissez le nom du fichier : ").strip().lower()

mime_types = {
    ".gif": "image/gif",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".pdf": "application/pdf",
    ".txt": "text/plain",
    ".zip": "application/zip"
}

for extension in mime_types:
    if file_name.endswith(extension):
        print(mime_types[extension])
        break
else:
    print("application/octet-stream")
