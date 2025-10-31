import numpy as np
import pywt
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.signal import welch
from scipy.stats import entropy
import pandas as pd

# === FUNGSI DENOISE DWT ===
def denoise_dwt(sinyal, wavelet='db4', level=1):
    coeffs = pywt.wavedec(sinyal, wavelet, level=level)
    sigma = np.median(np.abs(coeffs[-level])) / 0.6745
    threshold = sigma * np.sqrt(2 * np.log(len(sinyal)))
    coeffs_thresh = [coeffs[0]] + [pywt.threshold(c, threshold, mode='soft') for c in coeffs[1:]]
    sinyal_denoised = pywt.waverec(coeffs_thresh, wavelet)
    return sinyal_denoised[:len(sinyal)]

# === FUNGSI BASELINE CORRECTION (AsLS) ===
def baseline_correction(sinyal, lam=1e5, p=0.01, niter=10):
    L = len(sinyal)
    D = sparse.diags([1, -2, 1], [0, 1, 2], shape=(L-2, L))
    w = np.ones(L)
    for _ in range(niter):
        W = sparse.spdiags(w, 0, L, L)
        Z = W + lam * D.T @ D
        baseline = spsolve(Z, w * sinyal)
        w = p * (sinyal > baseline) + (1 - p) * (sinyal < baseline)
    sinyal_corrected = sinyal - baseline
    return sinyal_corrected


# === FUNGSI EKSTRAKSI FITUR ===
def extract_features(sinyal, fs=1.0):
    sinyal = np.array(sinyal)
    f_min = np.min(sinyal)
    f_max = np.max(sinyal)
    f_mean = np.mean(sinyal)
    f_std = np.std(sinyal)
    f_auc = np.trapz(np.abs(sinyal))
    frekuensi, psd = welch(sinyal, fs=fs, nperseg=min(256, len(sinyal)))
    psd_norm = psd / np.sum(psd) if np.sum(psd) != 0 else psd
    power_mean = np.mean(psd)
    spectral_entropy = entropy(psd_norm)
    return {
        "min": f_min,
        "max": f_max,
        "mean": f_mean,
        "std": f_std,
        "auc": f_auc,
        "power_mean": power_mean,
        "spectral_entropy": spectral_entropy
    }


# === PIPELINE FITUR UNTUK SEMUA SENSOR ===
def pipeline_features_only(data, fs=1.0, wavelet='db4', level=2, lam=1e5, p=0.01):
    result = {}
    for sensor_name, signal_data in data.items():
        if len(signal_data) == 0:
            result[sensor_name] = {}
            continue
        sinyal = np.array(signal_data, dtype=float)
        sinyal_denoised = denoise_dwt(sinyal, wavelet=wavelet, level=level)
        sinyal_corrected = baseline_correction(sinyal_denoised, lam=lam, p=p)
        fitur = extract_features(sinyal_corrected, fs=fs)
        result[sensor_name] = fitur
    return result


# === KONVERSI FITUR KE ARRAY 1D ===
def features_to_array(features_dict, feature_order=None):
    if feature_order is None:
        feature_order = ["min", "max", "mean", "std", "auc", "power_mean", "spectral_entropy"]
    array_list = []
    for sensor in sorted(features_dict.keys()):
        sensor_features = features_dict[sensor]
        array_list.extend([sensor_features[f] for f in feature_order])
    return np.array(array_list)


def features_to_dataframe(features_dict, feature_order=None):
    """
    Mengubah dictionary fitur per sensor menjadi DataFrame pandas.
    Kolom akan bernama seperti 'sensor_fitur', misal 'mics_mean'.
    """
    if feature_order is None:
        feature_order = ["min", "max", "mean", "std", "auc", "power_mean", "spectral_entropy"]

    data = {}
    for sensor in sorted(features_dict.keys()):
        sensor_features = features_dict[sensor]
        for f in feature_order:
            col_name = f"{sensor}_{f}"
            data[col_name] = [sensor_features[f]]  # buat 1 baris per sample

    df = pd.DataFrame(data)
    return df

def form_encoder(data):
    encoded_data = {}
    if data["family_history"] == "yes":
        encoded_data["family_history"] = 1
    else:
        encoded_data["family_history"] = 0
        
    if data["smoking_vaping"] == "yes":
        encoded_data["smoking_vaping"] = 1
    else:
        encoded_data["smoking_vaping"] = 0
    
    if data["alcohol"] == "yes":
        encoded_data["alcohol"] = 1
    else:
        encoded_data["alcohol"] = 0
    
    if data["gender"] == "male":
        encoded_data["gender"] = 1
    else:
        encoded_data["gender"] = 0
    
    encoded_data["age_years"] = int(data["age_years"])
    encoded_data["time_since_meal_min"] = float(data["time_since_meal_min"])
    encoded_data["height_cm"] = float(data["height_cm"])
    encoded_data["weight_kg"] = float(data["weight_kg"])
    encoded_data["exercise_min"] = float(data["exercise_min"])
    encoded_data["sleep_hours"] = float(data["sleep_hours"])
    
    return encoded_data