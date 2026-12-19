import sys
from pathlib import Path
p=Path(sys.argv[1])/'src/lib/auth/__tests__/authManager.test.ts'
t=p.read_text()
a=t.index('    // The callback URL embeds')
b=t.index('    // The one-time code from the loopback',a)
assert t[a:b].count('expect(api.socialSignInUrl)')==2 and 'accounts.google.com/authorize' in t[a:b]
p.write_text(t[:a]+'''    // The HODLmind website handles both Google and wallet sign-in.
    expect(api.socialSignInUrl).not.toHaveBeenCalled();
    expect(ipc.openExternal).toHaveBeenCalledOnce();
    expect(ipc.openExternal).toHaveBeenCalledWith(
      "https://door.hodlmind.org/app/signin?redirect=http%3A%2F%2F127.0.0.1%3A5123%2Fcb%3Fstate%3Dtest-nonce",
    );
    const browser = vi.mocked(ipc.openExternal).mock.invocationCallOrder[0];
    expect(browser).toBeGreaterThan(vi.mocked(ipc.googleOauthListen).mock.invocationCallOrder[0]);
    expect(browser).toBeLessThan(vi.mocked(ipc.googleOauthAwait).mock.invocationCallOrder[0]);
'''+t[b:])

