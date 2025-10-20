import requests
from typing import Dict, Any
from urllib.parse import urlparse


def summarize1(text: str, api_key: str, url: str) -> str:
    headers = {
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": urlparse(url).netloc,
        "Content-Type": "application/json; charset=UTF-8",
    }
    body: Dict[str, Any] = {"text": text, "length": "15", "style": "text"}
    response = requests.post(url, headers=headers, json=body, timeout=60)
    if response.status_code != 200:
        raise ValueError(f"Ошибка {response.status_code}: {response.text}")
    try:
        data: Dict[str, Any] = response.json()
        return (
            data.get("summary")
            or data.get("result")
            or data.get("text")
            or data.get("content")
            or str(data)
        )
    except Exception:
        return response.text


def translate1(text: str, api_key: str, url: str, rapidapi_host: str | None = None, field_name: str = "q") -> str:
    headers = {
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": rapidapi_host or urlparse(url).netloc,
        "Content-Type": "application/json; charset=UTF-8",
        "Accept": "application/json",
    }
    body: Dict[str, Any] = {field_name: text}
    response = requests.post(url, headers=headers, json=body, timeout=60)
    if response.status_code != 200:
        raise ValueError(f"Ошибка {response.status_code}: {response.text}")
    try:
        data: Dict[str, Any] = response.json()
        return (
            data.get("translatedText")
            or data.get("text")
            or data.get("result")
            or data.get("content")
            or str(data)
        )
    except Exception:
        return response.text


def summarize2(text: str, api_key: str, url: str, rapidapi_host: str | None = None, field_name: str = "text") -> str:
    headers = {
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": rapidapi_host or urlparse(url).netloc,
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "application/json",
    }
    form = {field_name: text}
    response = requests.post(url, headers=headers, data=form, timeout=60)
    if response.status_code != 200:
        raise ValueError(f"Ошибка {response.status_code}: {response.text}")
    try:
        data: Dict[str, Any] = response.json()
        return (
            data.get("summary")
            or data.get("result")
            or data.get("text")
            or data.get("content")
            or str(data)
        )
    except Exception:
        return response.text

