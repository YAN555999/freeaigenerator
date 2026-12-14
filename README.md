# FreeAIGenerator.ai

This repository contains two tools for checking speech scripts and a public guide to FreeAIGenerator.ai. [Check a script in your browser or terminal](#check-an-alloy-speech-script-before-generating-an-mp3), or follow the guide below to generate an image or trim a video.

## License

The [MIT License](LICENSE) covers only the [browser checker](alloy-script-check.html), including its embedded JavaScript and CSS, and the [Python checker](voice_preflight.py). All other files, media, branding, and the hosted FreeAIGenerator.ai service are outside this grant.

## Generate an image without signing up

[Try the free image generator](https://freeaigenerator.ai/ai-image-generator-no-signup/). Describe an image in the guest form, select **Generate**, and save the resulting JPEG. The guest trial allows one image per browser every 30 days, subject to availability.

For a starting point, [open the blue teapot prompt](https://freeaigenerator.ai/studio/guest-image/?lang=en&example=blue-teapot). You can edit it before generating. The image on the tool page is an earlier FLUX.1 schnell example. A new generation may look different.

## Find an API model by task

Open a search in your browser:

- [Find an image-editing model](https://freeaigenerator.ai/models/?q=AI%20photo%20editor#api-models)
- [画像生成 API のモデルを探す](https://freeaigenerator.ai/models/?q=%E7%94%BB%E5%83%8F%E7%94%9F%E6%88%90%20api#api-models)
- [查詢 AI 語音生成型號](https://freeaigenerator.ai/models/?q=ai%E8%AA%9E%E9%9F%B3%E7%94%9F%E6%88%90#api-models)
- [找免費語音試聽](https://freeaigenerator.ai/models/?q=ai%E8%81%B2%E9%9F%B3%E7%94%9F%E6%88%90%E5%85%8D%E8%B2%BB#api-models)

日本語の[料金と PNG 生成のリクエスト例](https://freeaigenerator.ai/ja/ai-image-generator-api/)では、必要なクレジットと API の呼び出し方を確認できます。

[繁體中文語音指南](https://freeaigenerator.ai/zh-TW/ai-voice-generator/)提供 Kore 試聽。上面的免費語音搜尋連到 Alloy 的現成 MP3，使用 API 合成新語音需要付費方案的開發者金鑰。

To edit an existing image, search the public catalog for “AI photo editor”, then look up the returned model ID. Both requests are read-only and work without a key.

```sh
curl -fsSG --data-urlencode 'q=AI photo editor' \
  'https://freeaigenerator.ai/api/v1/catalog/search'

curl -fsS \
  'https://freeaigenerator.ai/api/v1/catalog/models/openai-gpt-image-2-6-flare-edit'
```

The search result identifies the edit variant as `openai-gpt-image-2-6-flare-edit`. Its details give the `image-edit` workflow, current site-credit cost, and documentation link. Submitting a job requires a paid-plan API key.

[Flare image generation and editing](https://freeaigenerator.ai/models/gpt-image-2-6-flare/) · [Alloy text to speech](https://freeaigenerator.ai/models/openai-tts-1-alloy/) · [Luna text generation](https://freeaigenerator.ai/models/gpt-6-luna/) · [OpenAPI 1.2 (JSON)](https://freeaigenerator.ai/developer-api.json)

## Check an Alloy speech script before generating an MP3

[Open the Alloy script checker](https://yan555999.github.io/freeaigenerator/alloy-script-check.html). Paste your script to count UTF-16 units under FreeAIGenerator’s published limit. The browser keeps the text on your device. To use the current model limit from a terminal, run this from a clone of the repository with Python 3:

```sh
python3 voice_preflight.py < script.txt
```

The command fetches the public model listing once and counts the input locally. It exits with 0 when the script fits, 1 for empty or oversized input, or 2 if it cannot complete the check. [Read the voice API request and download example](https://freeaigenerator.ai/ai-voice-generator-api/).

## Trim an MP4 in your browser

[Open the MP4 trimmer](https://freeaigenerator.ai/ai-video-generator/#trim). Choose a video from your device or try the five-second blue mug sample. Set the start and end times, export the clip, and download it. Trimming runs locally, without an account or a video upload.

### Where the blue mug clip came from

We gave Wan 2.2 and Runway the same photo and asked for a slow camera move toward the mug while the price tag stayed still. At four seconds, the Wan clip shows a hand touching the tag. The Runway clip has moved in close enough that the tag is out of view. We recorded one clip per model. [Watch both clips and download the reference photo](https://freeaigenerator.ai/compare-ai-video-models/#mug-comparison).

For current cloud video availability, see the [video workspace](https://freeaigenerator.ai/ai-video-generator/).

### Remove sound and keep the full clip

Download the [five-second original with three notes](https://yan555999.github.io/freeaigenerator/media/three-notes.mp4). In the trimmer, choose **Open MP4**, leave the selection at **0 to 5 seconds**, select **Remove audio**, then choose **Export MP4** and **Save clip**.

The [muted export](https://yan555999.github.io/freeaigenerator/media/three-notes-muted.mp4) retains all five seconds. The original file is 46,370 bytes with H.264 video and AAC audio. The exported file is 23,179 bytes with the same H.264 video stream. [Play both clips side by side](https://yan555999.github.io/freeaigenerator/#remove-audio).

### Keep the sound when trimming the middle two seconds

Open the same five-second practice clip. Set Start to 2 seconds and End to 4 seconds. Leave **Remove audio** unchecked, export, and save the MP4. You should hear E followed by G as their circles light up. [Play the two-second result](https://yan555999.github.io/freeaigenerator/#keep-audio) or [download the trimmed MP4 with sound](https://yan555999.github.io/freeaigenerator/media/three-notes-middle-with-sound.mp4).
