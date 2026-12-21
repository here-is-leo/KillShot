"""loader.py — لودر obfuscated (T1027)"""
import base64
import importlib

_MOD = {
    "1": "cmVjb24=",
    "2": "YmVhY29u",
    "3": "c2hlbGw=",
    "4": "cGVyc2lzdA==",
    "5": "cmFuc29t",
    "6": "cmVwbGljYXRvcg==",
}

_CFG = {
    "1": "cmVjb24=",
    "2": "YmVhY29u",
    "3": "c2hlbGw=",
    "4": "cGVyc2lzdA==",
    "5": "cmFuc29t",
    "6": "cmVwbGljYXRl",
}


def _d(b64: str) -> str:
    return base64.b64decode(b64).decode("utf-8")


def load(code: str):
    if code not in _MOD:
        raise ValueError(f"کد ناشناخته: {code!r}")
    return importlib.import_module(f"modules.{_d(_MOD[code])}")


def cfg_key(code: str) -> str:
    if code not in _CFG:
        raise ValueError(f"کد ناشناخته: {code!r}")
    return _d(_CFG[code])