def main():
    import hashlib, hmac, json, requests

    secret = "hg2026_python_engineer@!"
    endpoint = "https://howgood-apply-api.howgood.workers.dev/apply"

    payload = {
        "name": "Malik Ingham",
        "email": "mingham2016@gmail.com",
        "resume": "https://drive.google.com/file/d/1Vu80IvoVN0HfseMFpOnqnfPy9MA4QAR-/view?usp=share_link",       # URL to your resume
        "location": "Miami, FL",     # e.g. "New York, NY"
        "linkedin": "https://linkedin.com/in/malikingham",
        "codeLink": "https://github.com/MalikIngham/howgood",     # URL to the repo/gist containing THIS script
        "yearsPython": 6,
        "yearsDjango": 4,
        "notes": "Validation requires a fully qualified URL including the secure protocol. Links must explicitly begin with https://. Currently errors if a url doesn't include https://. "
    }

    body = json.dumps(payload)
    signature = hmac.new(secret.encode(), body.encode(), hashlib.sha256).hexdigest()

    resp = requests.post(
        endpoint,
        data=body,
        headers={
            "Content-Type": "application/json",
            "X-HMAC-Signature": signature,
        },
    )
    print(resp.status_code, resp.json())


if __name__ == "__main__":
    main()
