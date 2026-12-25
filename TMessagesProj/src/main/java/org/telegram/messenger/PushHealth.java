package org.telegram.messenger;

import java.util.HashMap;

public final class PushHealth {
    public static final PushHealth INSTANCE = new PushHealth();
    public enum Event { UNKNOWN, REQUESTING, READY, FAILED, REGISTERING, REGISTERED, REJECTED, RECEIVED }

    private final HashMap<Integer, Event> registrations = new HashMap<>();
    private final HashMap<Integer, Long> received = new HashMap<>();
    private volatile boolean available, permitted;
    private volatile Event token = Event.UNKNOWN;
    private int generation;

    public static boolean accepts(int active, int firebase) { return active == firebase; }

    public void environment(boolean services, boolean permission) {
        available = services;
        permitted = permission;
    }

    public boolean available() { return available; }
    public boolean permitted() { return permitted; }
    public Event token() { return token; }

    public synchronized int requestToken() {
        token = Event.REQUESTING;
        return ++generation;
    }

    public synchronized boolean finishRequest(int request, boolean success) {
        if (generation != request || token != Event.REQUESTING) return false;
        token = success ? Event.READY : Event.FAILED;
        return true;
    }

    public synchronized void refreshed() {
        generation++;
        token = Event.READY;
    }

    public synchronized void record(int account, Event event, long time) {
        if (event == Event.RECEIVED) {
            received.put(account, Math.max(lastPush(account), time));
        } else {
            registrations.put(account, event);
        }
    }

    public synchronized Event registration(int account) {
        Event event = registrations.get(account);
        return event == null ? Event.UNKNOWN : event;
    }

    public boolean registered(int account) { return registration(account) == Event.REGISTERED; }

    public synchronized long lastPush(int account) {
        Long time = received.get(account);
        return time == null ? 0 : time;
    }

    public synchronized void clear(int account) {
        registrations.remove(account);
        received.remove(account);
    }
}
