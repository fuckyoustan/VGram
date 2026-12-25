package org.telegram.messenger;

public class PushRegistrationTest {
    public static void main(String[] args) {
        PushRegistration previous = new PushRegistration(2, "first");
        assert !previous.needsRequest(2, "first", false);
        assert previous.needsRequest(2, "first", true);
        assert previous.needsRequest(13, "first", false);
        assert previous.needsRequest(2, "second", false);
        assert previous.provider == 2 && previous.token.equals("first");
        assert PushRegistration.NONE.needsRequest(2, "first", false);
        assert !PushRegistration.NONE.needsRequest(2, "", true);
        assert !previous.needsRequest(2, null, true);
    }
}
