package org.telegram.messenger;

import java.util.Arrays;

public class LocalNameFilterTest {
    static boolean[] reference(String[] names, String[] terms) {
        boolean[] hits = new boolean[names.length];
        for (int i = 0; i < names.length; i++) {
            for (String q : terms) {
                if (!q.isEmpty() && (names[i].startsWith(q) || names[i].contains(" " + q))) {
                    hits[i] = true;
                    break;
                }
            }
        }
        return hits;
    }

    public static void main(String[] args) {
        assert LocalNameFilter.current(0, 0, 2, 2, 4, 4);
        assert !LocalNameFilter.current(0, 1, 2, 2, 4, 4);
        assert !LocalNameFilter.current(0, 0, 2, 3, 4, 4);
        assert !LocalNameFilter.current(0, 0, 2, 2, 4, 5);
        if (args.length > 0) {
            assert LocalNameFilter.match(new String[]{"ana"}, new String[]{"a"}) == null;
            return;
        }
        String[] cases = {"ana", "dwi ana", "nana", "ana", "иван", "ivan", "@ivan", "halo 🏝️", "a\0b", ""};
        for (String[] q : new String[][]{{"ana"}, {"ив", "iv"}, {"@iv"}, {"🏝️"}, {"a\0"}, {""}, {}}) {
            assert Arrays.equals(reference(cases, q), LocalNameFilter.match(cases, q));
        }
        for (int size : new int[]{50, 200, 600}) {
            String[] names = new String[size];
            Arrays.setAll(names, i -> cases[i % cases.length]);
            String[] q = {"ив", "iv"};
            long[] java = new long[100], jni = new long[100];
            for (int i = -50; i < 100; i++) {
                long start = System.nanoTime();
                boolean[] expected = reference(names, q);
                long mid = System.nanoTime();
                boolean[] result = LocalNameFilter.match(names, q);
                long end = System.nanoTime();
                assert Arrays.equals(expected, result);
                if (i >= 0) { java[i] = mid - start; jni[i] = end - mid; }
            }
            Arrays.sort(java);
            Arrays.sort(jni);
            System.out.printf("%d names host p95 ns Java=%d JNI=%d%n", size, java[94], jni[94]);
        }
    }
}
