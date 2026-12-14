# SPDX-FileCopyrightText: 2026 YAN555999
# SPDX-License-Identifier: MIT
"""Check a UTF-8 script locally against the public FreeAIGenerator Alloy listing."""
import json
import sys
from urllib.error import URLError
from urllib.request import Request, urlopen

MODEL_URL = "https://freeaigenerator.ai/api/v1/catalog/models/openai-tts-1-alloy"
SAMPLE_URL = "https://freeaigenerator.ai/assets/alloy-export-sample.mp3"
GUIDE_URL = "https://freeaigenerator.ai/ai-voice-generator-api/"
# Match the site's JavaScript String.trim(), including the byte-order mark.
JS_WHITESPACE = "\u0009\u000a\u000b\u000c\u000d\u0020\u00a0\u1680\u2028\u2029\u202f\u205f\u3000\ufeff" + "".join(chr(i) for i in range(0x2000, 0x200B))


def check(script, model):
    if not isinstance(model, dict):
        raise ValueError("The catalog response must be a model object.")
    if model.get("id") != "openai-tts-1-alloy" or model.get("workflow") != "text-to-speech" or model.get("inputUnit") != "utf16-units":
        raise ValueError("The published model contract changed.")
    limit = model.get("inputLimit")
    credits = model.get("credits")
    if type(limit) is not int or limit <= 0 or type(credits) is not int or credits < 0:
        raise ValueError("The catalog did not supply a valid input limit and credit cost.")
    normalized = script.strip(JS_WHITESPACE)
    units = len(normalized.encode("utf-16-le")) // 2
    print(f"Alloy script: {units} / {limit} UTF-16 units after trimming surrounding whitespace")
    if units > limit:
        print(f"Remove at least {units - limit} UTF-16 units.")
    elif not units:
        print("Enter a script with at least one non-whitespace character.")
    else:
        print(f"{limit - units} units remain.")
    print(f"Public listing: {credits} site credits for one generated MP3. A paid workspace key and a fresh authorized quote are required for generation.")
    print(f"Listen to the recorded sample: {SAMPLE_URL}")
    print(f"Generation and download example: {GUIDE_URL}")
    return 0 if 0 < units <= limit else 1


def main():
    try:
        script = sys.stdin.buffer.read().decode("utf-8")
        request = Request(MODEL_URL, headers={"Accept": "application/json", "User-Agent": "FreeAIGenerator-AlloyPreflight/1.0"})
        with urlopen(request, timeout=12) as response:
            model = json.load(response)
        return check(script, model)
    except (OSError, URLError, ValueError) as error:
        print(f"Could not check the script: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
