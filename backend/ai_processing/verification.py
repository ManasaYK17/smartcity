# Verification and violence detection utilities.
import os
try:
    import tensorflow as tf
except Exception:
    tf = None

_MODEL = None

def _load_model():
    global _MODEL
    if _MODEL is not None:
        return _MODEL
    path = os.getenv('VIOLENCE_MODEL_PATH')
    if path and os.path.exists(path) and tf is not None:
        try:
            _MODEL = tf.keras.models.load_model(path)
        except Exception:
            _MODEL = None
    return _MODEL


def compare_before_after(before_path, after_path):
    # For now, return True (stub). Replace with proper image-diff/ML compare.
    return True


def detect_violence_in_video(video_path):
    """Run a violence detection model on the video file.
    Returns confidence float between 0 and 1.
    If a TF model is provided via `VIOLENCE_MODEL_PATH`, attempt to load and run it.
    Otherwise returns 0.0 as default (no violence detected).
    """
    model = _load_model()
    if model is None:
        return 0.0

    # NOTE: Real video preprocessing is required for your model. This is a placeholder
    # that demonstrates where to plug model inference. Implement frame extraction
    # and preprocessing matching your model's expected input.
    try:
        # Example: if model expects (batch, H, W, C) images, feed dummy tensor
        import numpy as np
        dummy = np.zeros((1, 224, 224, 3), dtype='float32')
        preds = model.predict(dummy)
        # Interpret prediction to a confidence [0,1]
        if hasattr(preds, '__len__'):
            val = float(preds[0][0]) if hasattr(preds[0], '__len__') else float(preds[0])
            return max(0.0, min(1.0, val))
        return 0.0
    except Exception:
        return 0.0
