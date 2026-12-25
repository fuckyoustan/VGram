package org.telegram.messenger;

public final class LocalNameFilter {
    private static final class Native {
        static final boolean loaded = load();

        private static boolean load() {
            try {
                System.loadLibrary("miuix_search");
                return true;
            } catch (LinkageError | SecurityException ignored) {
                return false;
            }
        }
    }

    private static native boolean[] nativeMatch(String[] names, String[] terms);

    public static boolean[] match(String[] names, String[] terms) {
        if (!Native.loaded) return null;
        try {
            boolean[] hits = nativeMatch(names, terms);
            return hits != null && hits.length == names.length ? hits : null;
        } catch (LinkageError | RuntimeException ignored) {
            return null;
        }
    }

    public static boolean current(int owner, int selected, long userId, long activeUserId, int request, int latest) {
        return owner == selected && userId != 0 && userId == activeUserId && request == latest;
    }
}
