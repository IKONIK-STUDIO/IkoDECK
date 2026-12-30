from ctypes import cast, POINTER

from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

STEP = 0.02  # 2% per encoder click


def _endpoint():
    speakers = AudioUtilities.GetSpeakers()
    # Newer pycaw versions expose the volume control directly
    if hasattr(speakers, "EndpointVolume"):
        return speakers.EndpointVolume
    # Older pycaw versions need the interface activated
    interface = speakers.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    return cast(interface, POINTER(IAudioEndpointVolume))


def get_volume() -> float:
    return _endpoint().GetMasterVolumeLevelScalar()


def change_volume(steps: int) -> float:
    endpoint = _endpoint()
    level = endpoint.GetMasterVolumeLevelScalar() + steps * STEP
    level = min(1.0, max(0.0, level))
    endpoint.SetMasterVolumeLevelScalar(level, None)
    return level


def toggle_mute() -> bool:
    endpoint = _endpoint()
    muted = not bool(endpoint.GetMute())
    endpoint.SetMute(muted, None)
    return muted