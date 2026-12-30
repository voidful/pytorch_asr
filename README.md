# pytorch_asr

Inspect the final decoding step of a CNN acoustic model without loading a checkpoint. Supply the predicted token ID at each frame and the blank ID.

## Try it offline

Run [ctc_decode.py](ctc_decode.py) with Python 3.10 or newer from this directory. The [synthetic input](example.json) uses only the standard library.

```sh
python3 ctc_decode.py example.json
```

Expected JSON

```json
{"tokens": [1, 1, 2]}
```

Merge consecutive equal IDs before removing blanks. The two 1s separated by a blank should remain distinct. To compare a PyTorch run, export a single unpadded sequence after argmax along the vocabulary dimension. This utility does not measure recognition quality.
