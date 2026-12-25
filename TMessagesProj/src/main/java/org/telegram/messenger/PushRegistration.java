package org.telegram.messenger;

final class PushRegistration {
    static final PushRegistration NONE = new PushRegistration(0, "");

    final int provider;
    final String token;

    PushRegistration(int provider, String token) {
        this.provider = provider;
        this.token = token;
    }

    boolean needsRequest(int type, String candidate, boolean refresh) {
        return candidate != null && !candidate.isEmpty()
                && (refresh || provider != type || !candidate.equals(token));
    }
}
