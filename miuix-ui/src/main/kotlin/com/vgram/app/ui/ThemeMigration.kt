package com.vgram.app.ui

interface MigrationStore {
    fun reserveId(source: String, target: String): Int
    fun copyVariant(source: String, target: String, id: Int): Boolean
    fun commitIfUnchanged(source: String, target: String, id: Int): Boolean
}

object ThemeMigration {
    @JvmStatic fun base(key: String?) = when (key) {
        "Miuix Day" -> "Day"
        "Miuix Night" -> "Night"
        else -> key
    }

    @JvmStatic fun nextId(used: Set<Int>, floor: Int): Int {
        var id = floor.coerceAtLeast(100)
        while (id in used) id++
        return id
    }

    @JvmStatic fun migrate(source: String, target: String, store: MigrationStore): Boolean {
        val id = store.reserveId(source, target)
        return id >= 100 && store.copyVariant(source, target, id) && store.commitIfUnchanged(source, target, id)
    }
}
