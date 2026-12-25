import org.telegram.messenger.PushHealth;
import static org.telegram.messenger.PushHealth.Event.*;

public class PushHealthTest {
    static void isolatedRegistration() {
        PushHealth health = new PushHealth();
        health.record(0, REGISTERED, 1);
        assert health.registered(0) && !health.registered(1);
        health.record(1, REGISTERED, 2);
        health.record(0, RECEIVED, 3);
        health.record(0, RECEIVED, 3);
        health.record(0, RECEIVED, 2);
        assert health.lastPush(0) == 3 && health.lastPush(1) == 0;
        health.clear(0);
        assert !health.registered(0) && health.registered(1) && health.lastPush(0) == 0;
        health.record(1, REGISTERING, 4);
        assert !health.registered(1);
        health.record(1, REJECTED, 5);
        assert health.registration(1) == REJECTED;
    }

    public static void main(String[] args) {
        isolatedRegistration();
        PushHealth health = new PushHealth();
        assert !PushHealth.accepts(13, 2) && PushHealth.accepts(2, 2);
        health.environment(true, false);
        int first = health.requestToken();
        int second = health.requestToken();
        assert health.token() == REQUESTING;
        assert !health.finishRequest(first, false);
        assert health.finishRequest(second, true);
        assert !health.finishRequest(second, false);
        assert health.token() == READY && health.available() && !health.permitted();
        int stale = health.requestToken();
        health.refreshed();
        assert !health.finishRequest(stale, false) && health.token() == READY;
        assert health.finishRequest(health.requestToken(), false) && health.token() == FAILED;
        health.environment(false, true);
        assert !health.available() && health.permitted();
    }
}
