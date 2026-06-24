import requests
from typing import List, Optional
from config import settings

class IPFetcher:
    @staticmethod
    def fetch_ip(sources: List[str], prefer_ipv4: bool = True) -> Optional[str]:
        """
        Fetch the public IP from the provided sources.
        Returns the first successful IP found that matches the preferred protocol.
        """
        for source in sources:
            try:
                # We use a simple request.
                # Some providers support ?ip=... but we just want the raw IP.
                response = requests.get(source, timeout=10)
                response.raise_for_status()
                ip = response.text.strip()

                # Basic check for IPv4/IPv6
                is_ipv4 = "." in ip
                is_ipv6 = ":" in ip

                if prefer_ipv4 and is_ipv4:
                    return ip
                if not prefer_ipv4 and is_ipv6:
                    return ip

                # If we reached here, we found an IP but it wasn't the preferred protocol.
                # We continue to next source.
                continue
            except Exception as e:
                print(f"Error fetching from {source}: {e}")
                continue
        return None

def get_public_ip() -> Optional[str]:
    # Determine which protocol we want based on settings
    if settings.ENABLE_IPV6:
        return IPFetcher.fetch_ip(settings.SOURCES, prefer_ipv4=False)
    else:
        return IPFetcher.fetch_ip(settings.SOURCES, prefer_ipv4=True)
