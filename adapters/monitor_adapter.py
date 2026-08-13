# adapters/monitor_adapter.py

def get_lan_monitor_status():
    """
    Returns status info for the future LAN monitor integration.
    """
    return {
        "status": "Awaiting Protocol",
        "message": "LAN integration ready — awaiting validated device protocol.",
        "compatible_devices": ["Philips IntelliVue", "GE Carescape", "Mindray BeneVision"],
        "available_drivers": ["HL7 v2.x Receiver", "Modbus TCP Client", "Serial-over-LAN Bridge"]
    }

def fetch_lan_monitor_data():
    """
    Mock method for future data fetch.
    """
    raise NotImplementedError("LAN monitor protocol not selected. Please connect via CSV or Image OCR.")
