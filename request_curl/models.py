import re
from io import BytesIO
import json
from typing import List, Optional, Dict, Any
import zlib
from http.cookiejar import CookieJar

import brotli
import pycurl

from request_curl.dict import CaseInsensitiveDict
from request_curl.helper import to_cookiejar

CURL_INFO_MAPPING: Dict[str, Any] = {
    "TOTAL_TIME": pycurl.TOTAL_TIME,
    "NAMELOOKUP_TIME": pycurl.NAMELOOKUP_TIME,
    "CONNECT_TIME": pycurl.CONNECT_TIME,
    "APPCONNECT_TIME": pycurl.APPCONNECT_TIME,
    "PRETRANSFER_TIME": pycurl.PRETRANSFER_TIME,
    "STARTTRANSFER_TIME": pycurl.STARTTRANSFER_TIME,
    "REDIRECT_TIME": pycurl.REDIRECT_TIME,
    "HTTP_CODE": pycurl.HTTP_CODE,
    "REDIRECT_COUNT": pycurl.REDIRECT_COUNT,
    "REDIRECT_URL": pycurl.REDIRECT_URL,
    "SIZE_UPLOAD": pycurl.SIZE_UPLOAD,
    "SIZE_DOWNLOAD": pycurl.SIZE_DOWNLOAD,
    "SPEED_DOWNLOAD": pycurl.SPEED_DOWNLOAD,
    "SPEED_UPLOAD": pycurl.SPEED_UPLOAD,
    "HEADER_SIZE": pycurl.HEADER_SIZE,
    "REQUEST_SIZE": pycurl.REQUEST_SIZE,
    "SSL_VERIFYRESULT": pycurl.SSL_VERIFYRESULT,
    "SSL_ENGINES": pycurl.SSL_ENGINES,
    "CONTENT_LENGTH_DOWNLOAD": pycurl.CONTENT_LENGTH_DOWNLOAD,
    "CONTENT_LENGTH_UPLOAD": pycurl.CONTENT_LENGTH_UPLOAD,
    "CONTENT_TYPE": pycurl.CONTENT_TYPE,
    "HTTPAUTH_AVAIL": pycurl.HTTPAUTH_AVAIL,
    "PROXYAUTH_AVAIL": pycurl.PROXYAUTH_AVAIL,
    "OS_ERRNO": pycurl.OS_ERRNO,
    "NUM_CONNECTS": pycurl.NUM_CONNECTS,
    "PRIMARY_IP": pycurl.PRIMARY_IP,
    "CURLINFO_LASTSOCKET": pycurl.LASTSOCKET,
    "EFFECTIVE_URL": pycurl.EFFECTIVE_URL,
    "INFO_COOKIELIST": pycurl.INFO_COOKIELIST,
    "RESPONSE_CODE": pycurl.RESPONSE_CODE,
    "HTTP_CONNECTCODE": pycurl.HTTP_CONNECTCODE,
}

HTTP_RES_HDR = re.compile(r"(?P<version>HTTP\/.*?)\s+(?P<code>\d{3})\s+(?P<message>.*)")


class Response:
    def __init__(
        self, curl: pycurl.Curl, body_output: BytesIO, headers_output: BytesIO
    ):
        self._curl: pycurl.Curl = curl

        self._body_output: BytesIO = body_output
        self._headers_output: BytesIO = headers_output

        self._status_code: Optional[int] = int(self._curl.getinfo(pycurl.HTTP_CODE))
        self._time_info = None
        self._content = False
        self._url = None
        self._text = None
        self._headers = None
        self._history: List[Any] = []
        self._headers_history: List[Any] = []
        self._cookie_jar = None

        self._response_info = {}
        self.__get_curl_info()
        self.__parse_headers_raw()
        self.__set_text()

    @property
    def url(self):
        pass

    @property
    def status_code(self):
        pass

    @property
    def headers(self):
        pass

    @property
    def json(self) -> Optional[dict]:
        pass

    @property
    def content(self) -> Optional[bytes]:
        pass

    @property
    def text(self) -> str:
        pass

    def __set_text(self):
        pass

    @property
    def cookies(self) -> CookieJar:
        pass

    def __parse_headers_raw(self):
        pass

    @staticmethod
    def __split_headers_blocks(raw_headers):
        pass

    @staticmethod
    def __decode_gzip(content):
        pass

    @staticmethod
    def __decode_br(content):
        pass

    def __get_curl_info(self) -> dict:
        pass

    def __get_header_value(self, key: str) -> str:
        pass
