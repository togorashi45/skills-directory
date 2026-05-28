#!/bin/bash
# Test Runware API integration

set -e

echo "Testing Runware API..."
echo ""

if [ -z "$RUNWARE_API_KEY" ]; then
    echo "❌ RUNWARE_API_KEY not set in environment"
    exit 1
fi

echo "✓ API key found"
echo ""

# Test 1: Simple text-to-image
echo "Test 1: Basic text-to-image generation"
echo "Generating: 'a red apple on a white table, professional product photography'"
echo ""

TASK_UUID=$(uuidgen)

RESPONSE=$(curl -s -X POST https://api.runware.ai/v1 \
  -H "Authorization: Bearer $RUNWARE_API_KEY" \
  -H "Content-Type: application/json" \
  -d "[{
    \"taskType\": \"imageInference\",
    \"taskUUID\": \"$TASK_UUID\",
    \"outputType\": \"URL\",
    \"outputFormat\": \"PNG\",
    \"positivePrompt\": \"a red apple on a white table, professional product photography, studio lighting, clean background\",
    \"negativePrompt\": \"blurry, low quality\",
    \"height\": 1024,
    \"width\": 1024,
    \"model\": \"runware:100@1\",
    \"steps\": 20,
    \"numberResults\": 1
  }]")

echo "Response:"
echo "$RESPONSE" | jq '.'
echo ""

# Extract image URL (handle both .data[0] and .[0] response formats)
IMAGE_URL=$(echo "$RESPONSE" | jq -r '(.data[0].imageURL // .[0].imageURL) // empty')

if [ -n "$IMAGE_URL" ]; then
    echo "✓ Image generated successfully!"
    echo "URL: $IMAGE_URL"
    echo ""
    echo "UUID: $(echo "$RESPONSE" | jq -r '(.data[0].imageUUID // .[0].imageUUID) // "N/A"')"
    echo "Cost: $(echo "$RESPONSE" | jq -r '(.data[0].cost // .[0].cost) // "N/A"')"
else
    echo "❌ Image generation failed"
    echo "Error: $(echo "$RESPONSE" | jq -r '.errors[0].message // "Unknown error"')"
    exit 1
fi

echo ""
echo "=== Test Complete ==="
echo ""
echo "Available models:"
echo "- runware:100@1 (default, fastest)"
echo "- runware:101@1 (SD 1.5, balanced)"
echo "- runware:102@1 (SDXL, highest quality)"
echo "- Any CivitAI model via AIR identifier"
echo ""
echo "Model Explorer: https://runware.ai/models"
echo "Docs: https://runware.ai/docs"
