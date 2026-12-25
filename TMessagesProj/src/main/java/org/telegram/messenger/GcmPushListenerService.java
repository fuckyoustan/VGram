/*
 * This is the source code of Telegram for Android v. 5.x.x.
 * It is licensed under GNU GPL v. 2 or later.
 * You should have received a copy of the license in this archive (see LICENSE).
 *
 * Copyright Nikolai Kudashov, 2013-2018.
 */

package org.telegram.messenger;

import androidx.annotation.NonNull;

import com.google.firebase.messaging.FirebaseMessagingService;
import com.google.firebase.messaging.RemoteMessage;

public class GcmPushListenerService extends FirebaseMessagingService {

    @Override
    public void onMessageReceived(RemoteMessage message) {
        if (!ApplicationLoader.isFirebaseActive()) return;
        String payload = message.getData().get("p");
        if (payload == null || payload.isEmpty()) return;
        ApplicationLoader.refreshPushEnvironment();
        PushListenerController.processRemoteMessage(PushListenerController.PUSH_TYPE_FIREBASE, payload, message.getSentTime());
    }

    @Override
    public void onNewToken(@NonNull String token) {
        AndroidUtilities.runOnUIThread(() -> {
            if (!ApplicationLoader.isFirebaseActive() || token.isEmpty()) return;
            ApplicationLoader.postInitApplication();
            PushHealth.INSTANCE.refreshed();
            SharedConfig.pushStringStatus = "";
            PushListenerController.sendRegistrationToServer(PushListenerController.PUSH_TYPE_FIREBASE, token);
        });
    }
}
