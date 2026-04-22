from http.cookiejar import CookieJar
from io import BytesIO
from typing import Dict, Optional, List, Any, Union
import json as _json
from urllib.parse import quote_plus

import pycurl
from requests.cookies import cookiejar_from_dict, merge_cookies

from request_curl.helper import get_cookie
from request_curl.models import Response


class Session:
    """A request_curl session.
    Provides cookie persistence, connection-pooling, and configuration.

    Basic Usage::

      >>> import request_curl
      >>> s = request_curl.Session()
      >>> s.get('https://httpbin.org/get')
      <Response [200]>

    Or as a context manager::

      >>> with request_curl.Session() as s:
      ...     s.get('https://httpbin.org/get')
      <Response [200]>
    """

    def __init__(
        self,
        headers: Dict[str, str] = None,
        cipher_suite: List[str] = None,
        http2: bool = False,
        proxies: str = "",
        verify: bool = True,
    ):
        self.curl = pycurl.Curl()
        self.headers = headers if headers else {}
        self.cipher_suite = cipher_suite if cipher_suite else []
        self.http2 = http2
        self.proxies = proxies
        self.verify = verify

        self.__debug_entries = []
        self.cookies = cookiejar_from_dict({})

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.curl.close()

    def __set_settings(self):
        pass

    def __set_proxies(self) -> None:
        pass

    def __add_cookies_to_session(self, cookies: CookieJar) -> None:
        pass

    def add_cookie(self, name: str, value: str, domain: str = "") -> None:
        pass

    def remove_all_cookies(self) -> None:
        pass

    def request(
        self,
        method: str,
        url: str,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, str]] = None,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        proxies: Optional[str] = None,
        timeout: Union[float, int] = 60,
        allow_redirects: bool = True,
        http2: bool = False,
        verify: bool = True,
        debug: bool = False,
    ):
        """Constructs a :class:`Request <Request>`, prepares it and sends it.
        Returns :class:`Response <Response>` object.

        :param method: method for the new :class:`Request` object.
        :param url: URL for the new :class:`Request` object.
        :param params: (optional) Dictionary or bytes to be sent in the query
            string for the :class:`Request`.
        :param data: (optional) Dictionary, list of tuples, bytes, or file-like
            object to send in the body of the :class:`Request`.
        :param json: (optional) json to send in the body of the
            :class:`Request`.
        :param headers: (optional) Dictionary of HTTP Headers to send with the
            :class:`Request`.
        :param proxies: (optional) URL of the proxy.
        :type proxies: string
        :param timeout: (optional) How long to wait for the server to send
            data before giving up, as a float, or a :ref:`(connect timeout,
            read timeout) <timeouts>` tuple.
        :type timeout: float
        :param allow_redirects: (optional) Set to True by default.
        :type allow_redirects: bool
        :param http2: (optional) Set http2 to True by default.
        :type http2: bool
        :param verify: (optional) Either a boolean, in which case it controls whether we verify
            the server's TLS certificate, or a string, in which case it must be a path
            to a CA bundle to use. Defaults to ``True``. When set to
            ``False``, requests will accept any TLS certificate presented by
            the server, and will ignore hostname mismatches and/or expired
            certificates, which will make your application vulnerable to
            man-in-the-middle (MitM) attacks. Setting verify to ``False``
            may be useful during local development or testing.
        :param debug: (optional) Set debug mode.
        :type debug: bool
        :rtype: Response
        """
        pass

    def debug_function(self, t, b):
        pass

    def get(self, url, **kwargs):
        r"""Sends a GET request. Returns :class:`Response` object."""
        pass

    def post(self, url, **kwargs):
        r"""Sends a POST request. Returns :class:`Response` object."""
        pass

    def options(self, url, **kwargs):
        r"""Sends a OPTIONS request. Returns :class:`Response` object."""
        pass

    def delete(self, url, **kwargs):
        r"""Sends a DELETE request. Returns :class:`Response` object."""
        pass

    def put(self, url, **kwargs):
        r"""Sends a PUT request. Returns :class:`Response` object."""
        pass
