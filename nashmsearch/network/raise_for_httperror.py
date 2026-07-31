# SPDX-License-Identifier: AGPL-3.0-or-later
"""Raise exception for an HTTP response is an error."""

import typing as t
from nashmsearch.exceptions import (
    NashmSearchEngineCaptchaException,
    NashmSearchEngineTooManyRequestsException,
    NashmSearchEngineAccessDeniedException,
)
from nashmsearch import get_setting

if t.TYPE_CHECKING:
    from nashmsearch.extended_types import SXNG_Response


def is_cloudflare_challenge(resp: "SXNG_Response"):
    if resp.status_code in [429, 503]:
        if ('__cf_chl_jschl_tk__=' in resp.text) or (
            '/cdn-cgi/challenge-platform/' in resp.text
            and 'orchestrate/jsch/v1' in resp.text
            and 'window._cf_chl_enter(' in resp.text
        ):
            return True
    if resp.status_code == 403 and '__cf_chl_captcha_tk__=' in resp.text:
        return True
    return False


def is_cloudflare_firewall(resp: "SXNG_Response"):
    return resp.status_code == 403 and '<span class="cf-error-code">1020</span>' in resp.text


def raise_for_cloudflare_captcha(resp: "SXNG_Response"):
    if resp.headers.get('Server', '').startswith('cloudflare'):
        if is_cloudflare_challenge(resp):
            # https://support.cloudflare.com/hc/en-us/articles/200170136-Understanding-Cloudflare-Challenge-Passage-Captcha-
            # suspend for 2 weeks
            raise NashmSearchEngineCaptchaException(
                message='Cloudflare CAPTCHA', suspended_time=get_setting('search.suspended_times.cf_NashmSearchEngineCaptcha')
            )

        if is_cloudflare_firewall(resp):
            raise NashmSearchEngineAccessDeniedException(
                message='Cloudflare Firewall',
                suspended_time=get_setting('search.suspended_times.cf_NashmSearchEngineAccessDenied'),
            )


def raise_for_recaptcha(resp: "SXNG_Response"):
    if resp.status_code == 503 and '"https://www.google.com/recaptcha/' in resp.text:
        raise NashmSearchEngineCaptchaException(
            message='ReCAPTCHA', suspended_time=get_setting('search.suspended_times.recaptcha_NashmSearchEngineCaptcha')
        )


def raise_for_captcha(resp: "SXNG_Response"):
    raise_for_cloudflare_captcha(resp)
    raise_for_recaptcha(resp)


def raise_for_httperror(resp: "SXNG_Response") -> None:
    """Raise exception for an HTTP response is an error.

    Args:
        resp (requests.Response): Response to check

    Raises:
        requests.HTTPError: raise by resp.raise_for_status()
        nashmsearch.exceptions.NashmSearchEngineAccessDeniedException: raise when the HTTP status code is 402 or 403.
        nashmsearch.exceptions.NashmSearchEngineTooManyRequestsException: raise when the HTTP status code is 429.
        nashmsearch.exceptions.NashmSearchEngineCaptchaException: raise when if CATPCHA challenge is detected.
    """
    if resp.status_code and resp.status_code >= 400:
        raise_for_captcha(resp)
        if resp.status_code in (402, 403):
            raise NashmSearchEngineAccessDeniedException(message='HTTP error ' + str(resp.status_code))
        if resp.status_code == 429:
            raise NashmSearchEngineTooManyRequestsException()
        resp.raise_for_status()
