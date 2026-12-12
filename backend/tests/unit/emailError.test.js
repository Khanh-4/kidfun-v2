const { toSafeEmailError } = require('../../src/services/emailService');

// Lỗi giả có cùng hình dạng GaxiosError mà Vercel đã log ngày 12/12/2026 (token là giá trị giả).
function fakeGaxiosInvalidGrant() {
  const err = new Error('invalid_grant');
  err.config = {
    url: 'https://oauth2.googleapis.com/token',
    data: new URLSearchParams({
      refresh_token: '1//FAKE-REFRESH-TOKEN',
      client_id: 'fake-client.apps.googleusercontent.com',
      client_secret: 'FAKE-SECRET',
    }),
  };
  err.response = { status: 400, data: { error: 'invalid_grant', error_description: 'Bad Request' } };
  return err;
}

describe('toSafeEmailError', () => {
  test('keeps only the reason and status of a Gaxios invalid_grant error', () => {
    const safe = toSafeEmailError(fakeGaxiosInvalidGrant());

    expect(safe.message).toBe('Gmail send failed: invalid_grant (HTTP 400)');
    expect(safe.code).toBe('EMAIL_SEND_FAILED');
    expect(safe.reason).toBe('invalid_grant');
    expect(safe.hint).toMatch(/GMAIL_REFRESH_TOKEN/);
  });

  test('never carries the refresh token, client id or request config', () => {
    const safe = toSafeEmailError(fakeGaxiosInvalidGrant());
    const dumped = JSON.stringify({ ...safe, message: safe.message, stack: safe.stack });

    expect(dumped).not.toContain('FAKE-REFRESH-TOKEN');
    expect(dumped).not.toContain('fake-client');
    expect(dumped).not.toContain('FAKE-SECRET');
    expect(safe.config).toBeUndefined();
    expect(safe.response).toBeUndefined();
  });

  test('falls back to the error code for network errors and has no hint', () => {
    const err = Object.assign(new Error('connect ETIMEDOUT'), { code: 'ETIMEDOUT' });

    const safe = toSafeEmailError(err);

    expect(safe.message).toBe('Gmail send failed: ETIMEDOUT');
    expect(safe.hint).toBeUndefined();
  });
});
