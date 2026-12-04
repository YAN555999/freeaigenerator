# FreeAIGenerator.ai

This repository contains a public landing page for FreeAIGenerator.ai. Open the hosted tools below to make an image or trim a video.

## Generate an image without signing up

[Try the free image generator](https://freeaigenerator.ai/ai-image-generator-no-signup/). Describe an image in the guest form, select **Generate**, and save the resulting JPEG. The guest trial allows one image per browser every 30 days, subject to availability.

For a starting point, [open the blue teapot prompt](https://freeaigenerator.ai/studio/guest-image/?lang=en&example=blue-teapot). You can edit it before generating. The image on the tool page is an earlier FLUX.1 schnell example. A new generation may look different.

## Find an API model by task

To edit an existing image, search the public catalog for “AI photo editor”, then look up the returned model ID. Both requests are read-only and work without a key.

```sh
curl -fsSG --data-urlencode 'q=AI photo editor' \
  'https://freeaigenerator.ai/api/v1/catalog/search'

curl -fsS \
  'https://freeaigenerator.ai/api/v1/catalog/models/openai-gpt-image-2-6-flare-edit'
```

The search result identifies the edit variant as `openai-gpt-image-2-6-flare-edit`. Its details give the `image-edit` workflow, current site-credit cost, and documentation link. Submitting a job requires a paid-plan API key.

[Flare image generation and editing](https://freeaigenerator.ai/models/gpt-image-2-6-flare/) · [Alloy text to speech](https://freeaigenerator.ai/models/openai-tts-1-alloy/) · [Luna text generation](https://freeaigenerator.ai/models/gpt-6-luna/) · [OpenAPI 1.2 (JSON)](https://freeaigenerator.ai/developer-api.json)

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
