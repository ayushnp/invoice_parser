import functions_framework
from google.cloud import storage
import datetime

@functions_framework.cloud_event
def process_invoice(cloud_event):
    from parser import extract_invoice
    from sheets import append_to_sheet
    data = cloud_event.data
    bucket_name = data["bucket"]
    file_name = data["name"]
    if not file_name.lower().endswith(".pdf"):
        print(f"Skipping: {file_name}")
        return
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(file_name)
    pdf_bytes = blob.download_as_bytes()
    print(f"Processing: {file_name}")
    result = extract_invoice(pdf_bytes)
    append_to_sheet(result, file_name)
    print(f"Done: {result}")

@functions_framework.http
def get_upload_url(request):
    import json, urllib.request, urllib.parse

    headers = {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type",
    }

    if request.method == "OPTIONS":
        return ("", 204, headers)

    filename = request.args.get("filename", "invoice.pdf")
    bucket = "invoice-parser-ayush-2026"

    token_req = urllib.request.Request(
        "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token",
        headers={"Metadata-Flavor": "Google"}
    )
    with urllib.request.urlopen(token_req) as r:
        token = json.loads(r.read())["access_token"]

    url = f"https://storage.googleapis.com/upload/storage/v1/b/{bucket}/o?uploadType=media&name={urllib.parse.quote(filename)}"
    result = {"url": url, "token": token}
    return (json.dumps(result), 200, {**headers, "Content-Type": "application/json"})