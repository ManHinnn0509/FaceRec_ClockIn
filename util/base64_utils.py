import base64

import numpy as np

def faceEncodingToBase64(encoding) -> str:
    try:
        return base64.b64encode(encoding).decode('utf-8')
    
    # ValueError: ndarray is not C-contiguous
    except ValueError as e:
        return base64.b64encode(np.ascontiguousarray(encoding)).decode('utf-8')

def faceEncodingFromBase64(base64Str, npType=np.float64) -> np.ndarray:
    return np.frombuffer(base64.b64decode(base64Str), npType)