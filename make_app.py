import os

def w(path, text):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.strip() + "\n")

NS = "http://" + "schemas." + "android." + "com/apk/" + "res/android"

w("settings.gradle", """
pluginManagement {
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories { google(); mavenCentral() }
}
rootProject.name = "Uroki"
include ':app'
""")

w("build.gradle", """
plugins {
    id 'com.android.application' version '8.2.2' apply false
    id 'org.jetbrains.kotlin.android' version '1.9.22' apply false
}
""")

w("gradle.properties", """
org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
""")

w("app/build.gradle", """
plugins {
    id 'com.android.application'
    id 'org.jetbrains.kotlin.android'
}
android {
    namespace 'com.ykt.uroki'
    compileSdk 34
    defaultConfig {
        applicationId "com.ykt.uroki"
        minSdk 24
        targetSdk 34
        versionCode 2
        versionName "2.0-MAX"
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = '17' }
}
dependencies {
    implementation 'androidx.core:core-ktx:1.12.0'
}
""")

w("app/src/main/AndroidManifest.xml", f"""
<manifest xmlns:android="{NS}">
    <uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM"/>
    <uses-permission android:name="android.permission.USE_EXACT_ALARM"/>
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
    <application
        android:label="Уроки"
        android:icon="@android:drawable/ic_menu_recent_history"
        android:theme="@android:style/Theme.DeviceDefault.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
        <receiver android:name=".UrokiWidget" android:exported="true" android:label="Уроки PRO">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE"/>
                <action android:name="android.intent.action.BOOT_COMPLETED"/>
                <action android:name="android.intent.action.TIME_SET"/>
                <action android:name="android.intent.action.TIMEZONE_CHANGED"/>
                <action android:name="com.ykt.uroki.ACTION_TICK"/>
            </intent-filter>
            <meta-data android:name="android.appwidget.provider" android:resource="@xml/widget_info"/>
        </receiver>
    </application>
</manifest>
""")

w("app/src/main/res/xml/widget_info.xml", f"""
<appwidget-provider xmlns:android="{NS}"
    android:minWidth="250dp"
    android:minHeight="115dp"
    android:targetCellWidth="4"
    android:targetCellHeight="2"
    android:updatePeriodMillis="1800000"
    android:initialLayout="@layout/widget_uroki"
    android:resizeMode="horizontal|vertical"
    android:widgetCategory="home_screen"/>
""")

w("app/src/main/res/drawable/bg_widget_dark.xml", f"""
<shape xmlns:android="{NS}">
    <solid android:color="#0B0F19"/>
    <corners android:radius="22dp"/>
    <stroke android:width="1dp" android:color="#1E293B"/>
</shape>
""")

w("app/src/main/res/drawable/bg_widget_light.xml", f"""
<shape xmlns:android="{NS}">
    <solid android:color="#F8FAFC"/>
    <corners android:radius="22dp"/>
    <stroke android:width="1dp" android:color="#CBD5E1"/>
</shape>
""")

w("app/src/main/res/drawable/bg_chip_dark.xml", f"""
<shape xmlns:android="{NS}">
    <solid android:color="#151C2E"/>
    <corners android:radius="14dp"/>
</shape>
""")

w("app/src/main/res/drawable/bg_chip_light.xml", f"""
<shape xmlns:android="{NS}">
    <solid android:color="#E2E8F0"/>
    <corners android:radius="14dp"/>
</shape>
""")

w("app/src/main/res/layout/widget_uroki.xml", f"""
<LinearLayout xmlns:android="{NS}"
    android:id="@+id/w_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="horizontal"
    android:padding="13dp"
    android:background="@drawable/bg_widget_dark">

    <LinearLayout
        android:id="@+id/w_left"
        android:layout_width="0dp"
        android:layout_height="match_parent"
        android:layout_weight="1.18"
        android:orientation="vertical"
        android:paddingEnd="10dp">

        <TextView
            android:id="@+id/w_status"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="СТАТУС"
            android:textSize="10sp"
            android:textStyle="bold"
            android:textColor="#3D7BFF"/>

        <TextView
            android:id="@+id/w_curr"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="2dp"
            android:text="Уроков нет"
            android:textSize="16sp"
            android:textStyle="bold"
            android:maxLines="1"
            android:ellipsize="end"
            android:textColor="#FFFFFF"/>

        <Chronometer
            android:id="@+id/w_timer"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="2dp"
            android:countDown="true"
            android:format="⏱ Осталось %s"
            android:textSize="11sp"
            android:textStyle="bold"
            android:textColor="#22C55E"
            android:visibility="gone"/>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="0dp"
            android:layout_weight="1"/>

        <LinearLayout
            android:id="@+id/w_chip"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:padding="8dp"
            android:background="@drawable/bg_chip_dark">

            <TextView
                android:id="@+id/w_next_time"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Далее"
                android:textSize="10sp"
                android:textColor="#94A3B8"/>

            <TextView
                android:id="@+id/w_next_subj"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Отдых"
                android:textSize="12sp"
                android:textStyle="bold"
                android:maxLines="1"
                android:ellipsize="end"
                android:textColor="#FFFFFF"/>
        </LinearLayout>
    </LinearLayout>

    <LinearLayout
        android:id="@+id/w_right"
        android:layout_width="0dp"
        android:layout_height="match_parent"
        android:layout_weight="1"
        android:orientation="vertical">

        <TextView
            android:id="@+id/w_day"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="ПН"
            android:textSize="11sp"
            android:textStyle="bold"
            android:textColor="#94A3B8"/>

        <TextView
            android:id="@+id/w_list"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="3dp"
            android:lineSpacingExtra="1.5dp"
            android:text="Список"
            android:textSize="10.5sp"
            android:maxLines="8"
            android:ellipsize="end"
            android:textColor="#E2E8F0"/>
    </LinearLayout>
</LinearLayout>
""")
w("app/src/main/java/com/ykt/uroki/Parser.kt", """
package com.ykt.uroki
import android.graphics.Color

data class Sched(
    val bells: List<Pair<Int, Int>>,
    val bellStr: List<String>,
    val bellsSat: List<Pair<Int, Int>>,
    val bellStrSat: List<String>,
    val days: Map<Int, List<String>>,
    val dark: Boolean,
    val accent: Int
)

object Parser {
    val DEF = \"\"\"
# Звонки
08:00-08:40
08:45-09:25
09:45-10:25
10:40-11:20
11:30-12:10
12:20-13:00
13:05-13:45

# Звонки Сб
08:00-08:40
08:50-09:30
09:40-10:20
10:30-11:10
11:20-12:00
12:10-12:50

# Пн
Разговоры о важном
Русский язык | 105
Геометрия | 109Б
Алгебра | 109Б
Английский язык | 205Б/305Б
Информатика | 308/304Б
ИП | 107Б

# Вт
ОБЗР
Информатика
Алгебра
ЭК мат
Английский язык
Физика
Химия

# Ср
Литература
Информатика
Физика
ЭК РНЗ
ЭК ОП
Алгебра
ВиС

# Чт
Английский язык
Физ-ра
Русский язык
Геометрия
Алгебра
ЭК РНЗ
Обществознание

# Пт
Литература
Литература
История
География
Информатика
Геометрия
Физ-ра

# Сб
-
История
Обществознание
Биология

# Тема: dark
# Цвет: #3D7BFF
\"\"\".trimIndent()

    private fun toMin(s: String): Int {
        val p = s.trim().split(":", ".")
        return if (p.size == 2) (p[0].toIntOrNull() ?: 0) * 60 + (p[1].toIntOrNull() ?: 0) else -1
    }

    fun parse(raw: String): Sched {
        val bells = mutableListOf<Pair<Int, Int>>()
        val bStr = mutableListOf<String>()
        val bellsSat = mutableListOf<Pair<Int, Int>>()
        val bStrSat = mutableListOf<String>()
        val days = mutableMapOf<Int, MutableList<String>>()
        for (i in 1..7) days[i] = mutableListOf()
        var dark = true
        var accent = Color.parseColor("#3D7BFF")
        var sec = ""
        val mapDay = mapOf("пн" to 1, "вт" to 2, "ср" to 3, "чт" to 4, "пт" to 5, "сб" to 6, "вс" to 7)

        for (line in raw.lines()) {
            val t = line.trim()
            if (t.isEmpty()) continue
            if (t.startsWith("#")) {
                val h = t.removePrefix("#").trim().lowercase()
                when {
                    h.startsWith("звонки сб") -> sec = "bells_sat"
                    h.startsWith("звонк") -> sec = "bells"
                    h.startsWith("тема:") -> dark = !h.contains("light")
                    h.startsWith("цвет:") -> {
                        val c = t.substringAfter(":").trim()
                        accent = try { Color.parseColor(c) } catch (_: Exception) { Color.parseColor("#3D7BFF") }
                    }
                    else -> {
                        val key = h.take(2)
                        if (mapDay.containsKey(key)) sec = key
                    }
                }
            } else if ((sec == "bells" || sec == "bells_sat") && t.contains("-")) {
                val p = t.split("-")
                val a = toMin(p[0]); val b = toMin(p[1])
                if (a >= 0 && b >= 0) {
                    val clean = p[0].trim().replace(".", ":") + "-" + p[1].trim().replace(".", ":")
                    if (sec == "bells_sat") { bellsSat.add(a to b); bStrSat.add(clean) }
                    else { bells.add(a to b); bStr.add(clean) }
                }
            } else if (mapDay.containsKey(sec)) {
                days[mapDay[sec]!!]?.add(t)
            }
        }
        if (bellsSat.isEmpty()) { bellsSat.addAll(bells); bStrSat.addAll(bStr) }
        return Sched(bells, bStr, bellsSat, bStrSat, days, dark, accent)
    }
}
""")
w("app/src/main/java/com/ykt/uroki/MainActivity.kt", """
package com.ykt.uroki
import android.app.Activity
import android.content.Context
import android.graphics.Color
import android.os.Bundle
import android.widget.*

class MainActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val prefs = getSharedPreferences("uroki", Context.MODE_PRIVATE)
        val scroll = ScrollView(this).apply { setBackgroundColor(Color.parseColor("#080D1A")) }
        val box = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(40, 56, 40, 56)
        }
        val title = TextView(this).apply {
            text = "Уроки PRO (Точный таймер)"
            textSize = 22f
            setTextColor(Color.WHITE)
        }
        val tip = TextView(this).apply {
            text = "• Тап по ЛЕВОЙ части виджета — мгновенно обновить\\n• Тап по ПРАВОМУ списку — открыть этот редактор\\n• Поддерживается # Звонки и # Звонки Сб"
            textSize = 12.5f
            setTextColor(Color.parseColor("#94A3B8"))
            setPadding(0, 12, 0, 20)
        }
        val edit = EditText(this).apply {
            setText(prefs.getString("raw", Parser.DEF))
            setTextColor(Color.WHITE)
            setBackgroundColor(Color.parseColor("#111827"))
            textSize = 14.5f
            setPadding(28, 28, 28, 28)
        }
        val btnSave = Button(this).apply {
            text = "💾 Сохранить и запустить таймер"
            setOnClickListener {
                prefs.edit().putString("raw", edit.text.toString()).apply()
                UrokiWidget.refreshAll(this@MainActivity)
                Toast.makeText(this@MainActivity, "Виджет и точный таймер обновлены!", Toast.LENGTH_SHORT).show()
            }
        }
        val btnReset = Button(this).apply {
            text = "🔄 Загрузить моё расписание по умолчанию"
            setOnClickListener {
                edit.setText(Parser.DEF)
                prefs.edit().putString("raw", Parser.DEF).apply()
                UrokiWidget.refreshAll(this@MainActivity)
                Toast.makeText(this@MainActivity, "Загружен встроенный шаблон!", Toast.LENGTH_SHORT).show()
            }
        }
        box.addView(title); box.addView(tip); box.addView(edit); box.addView(btnSave); box.addView(btnReset)
        scroll.addView(box)
        setContentView(scroll)
        UrokiWidget.refreshAll(this)
    }
}
""")

w("app/src/main/java/com/ykt/uroki/UrokiWidget.kt", """
package com.ykt.uroki
import android.app.*
import android.appwidget.*
import android.content.*
import android.graphics.Color
import android.os.*
import android.view.View
import android.widget.RemoteViews
import java.util.Calendar

class UrokiWidget : AppWidgetProvider() {
    override fun onReceive(ctx: Context, intent: Intent) {
        super.onReceive(ctx, intent)
        refreshAll(ctx)
    }
    override fun onUpdate(ctx: Context, mgr: AppWidgetManager, ids: IntArray) {
        refreshAll(ctx)
    }
    companion object {
        fun refreshAll(ctx: Context) {
            val mgr = AppWidgetManager.getInstance(ctx)
            val ids = mgr.getAppWidgetIds(ComponentName(ctx, UrokiWidget::class.java))
            if (ids.isEmpty()) return
            var nextWakeMin = -1
            for (id in ids) nextWakeMin = render(ctx, mgr, id)
            scheduleNext(ctx, nextWakeMin)
        }

        private fun scheduleNext(ctx: Context, targetMinOfDay: Int) {
            val am = ctx.getSystemService(Context.ALARM_SERVICE) as AlarmManager
            val pi = PendingIntent.getBroadcast(
                ctx, 777,
                Intent(ctx, UrokiWidget::class.java).setAction("com.ykt.uroki.ACTION_TICK"),
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            val cal = Calendar.getInstance()
            val nowMin = cal.get(Calendar.HOUR_OF_DAY) * 60 + cal.get(Calendar.MINUTE)
            val triggerMs = if (targetMinOfDay > nowMin) {
                cal.set(Calendar.HOUR_OF_DAY, targetMinOfDay / 60)
                cal.set(Calendar.MINUTE, targetMinOfDay % 60)
                cal.set(Calendar.SECOND, 1)
                cal.timeInMillis
            } else {
                System.currentTimeMillis() + 15 * 60 * 1000L
            }
            try {
                am.setExactAndAllowWhileIdle(AlarmManager.RTC, triggerMs, pi)
            } catch (_: SecurityException) {
                am.set(AlarmManager.RTC, triggerMs, pi)
            }
        }

        fun render(ctx: Context, mgr: AppWidgetManager, id: Int): Int {
            val raw = ctx.getSharedPreferences("uroki", Context.MODE_PRIVATE).getString("raw", Parser.DEF) ?: Parser.DEF
            val s = Parser.parse(raw)
            val v = RemoteViews(ctx.packageName, R.layout.widget_uroki)
            v.setInt(R.id.w_root, "setBackgroundResource", if (s.dark) R.drawable.bg_widget_dark else R.drawable.bg_widget_light)
            v.setInt(R.id.w_chip, "setBackgroundResource", if (s.dark) R.drawable.bg_chip_dark else R.drawable.bg_chip_light)
            val mainCol = if (s.dark) Color.WHITE else Color.parseColor("#0F172A")
            val subCol = if (s.dark) Color.parseColor("#94A3B8") else Color.parseColor("#475569")
            v.setTextColor(R.id.w_status, s.accent)
            v.setTextColor(R.id.w_curr, mainCol); v.setTextColor(R.id.w_next_subj, mainCol)
            v.setTextColor(R.id.w_list, if (s.dark) Color.parseColor("#E2E8F0") else mainCol)
            v.setTextColor(R.id.w_day, subCol); v.setTextColor(R.id.w_next_time, subCol)

            val cal = Calendar.getInstance()
            val dow = when (cal.get(Calendar.DAY_OF_WEEK)) {
                Calendar.MONDAY -> 1; Calendar.TUESDAY -> 2; Calendar.WEDNESDAY -> 3
                Calendar.THURSDAY -> 4; Calendar.FRIDAY -> 5; Calendar.SATURDAY -> 6; else -> 7
            }
            val bells = if (dow == 6) s.bellsSat else s.bells
            val bellStr = if (dow == 6) s.bellStrSat else s.bellStr
            val names = arrayOf("", "ПН", "ВТ", "СР", "ЧТ", "ПТ", "СБ", "ВС")
            val nowSec = cal.get(Calendar.HOUR_OF_DAY) * 3600 + cal.get(Calendar.MINUTE) * 60 + cal.get(Calendar.SECOND)
            val now = nowSec / 60
            val rawToday = s.days[dow].orEmpty()
            var showDay = dow
            var status = "УРОКИ ЗАКОНЧИЛИСЬ"
            var curr = "❚❚ Уроков нет"
            var nTime = "Свободное время"
            var nSubj = "Отдыхай"
            var activeIdx = -1
            var nextWake = -1
            var countdownSec = 0L

            var found = false
            for (i in rawToday.indices) {
                val subj = rawToday[i].replace("|", " • каб.")
                if (subj == "-" || i >= bells.size) continue
                val (st, en) = bells[i]
                if (now >= st && now < en) {
                    status = "СЕЙЧАС ${i + 1} УРОК (до ${bellStr[i].substringAfter("-")})"
                    curr = subj
                    activeIdx = i
                    nextWake = en
                    countdownSec = (en * 60L - nowSec).coerceAtLeast(1L)
                    val nxt = (i + 1 until rawToday.size).firstOrNull { rawToday[it] != "-" }
                    if (nxt != null && nxt < bells.size) {
                        nTime = "Далее в ${bellStr[nxt].substringBefore("-")}"
                        nSubj = rawToday[nxt].replace("|", " • каб.")
                    } else { nTime = "После звонка"; nSubj = "Уроки окончены!" }
                    found = true; break
                                } else if (now < st) {
                    val isFirst = (0 until i).all { rawToday[it] == "-" }
                    val diffMin = st - now
                    if (isFirst && diffMin > 60) {
                        status = "НЕТ УРОКОВ"
                        curr = "❚❚ Отдых"
                        nextWake = st - 60
                        countdownSec = 0L
                    } else {
                        status = if (isFirst) "ДО НАЧАЛА УРОКОВ" else "ПЕРЕМЕНА"
                        curr = if (isFirst) "Скоро урок" else "Перерыв"
                        nextWake = st
                        countdownSec = (st * 60L - nowSec).coerceAtLeast(1L)
                    }
                    nTime = "Начало в ${bellStr[i].substringBefore("-")}"
                    nSubj = subj
                    found = true; break
                }
                
            }

            if (countdownSec > 0L) {
                v.setViewVisibility(R.id.w_timer, View.VISIBLE)
                v.setChronometer(R.id.w_timer, SystemClock.elapsedRealtime() + countdownSec * 1000L, "⏱ Осталось %s", true)
            } else {
                v.setViewVisibility(R.id.w_timer, View.GONE)
            }

            if (!found || rawToday.all { it == "-" }) {
                for (add in 1..7) {
                    val nd = (dow - 1 + add) % 7 + 1
                    val nl = s.days[nd].orEmpty()
                    val firstIdx = nl.indexOfFirst { it != "-" }
                    if (firstIdx >= 0) {
                        showDay = nd
                        val nb = if (nd == 6) s.bellStrSat else s.bellStr
                        val t0 = nb.getOrNull(firstIdx)?.substringBefore("-") ?: "08:00"
                        nTime = "${names[nd]} к ${firstIdx + 1} уроку ($t0)"
                        nSubj = nl[firstIdx].replace("|", " • каб.")
                        break
                    }
                }
            }

            val listItems = s.days[showDay].orEmpty()
            val formatted = if (listItems.isEmpty()) "Выходной" else listItems.mapIndexed { idx, it ->
                val mark = if (showDay == dow && idx == activeIdx) "▶ " else ""
                "$mark${idx + 1}. ${it.replace("|", " ·")}"
            }.joinToString("\\n")

            v.setTextViewText(R.id.w_day, if (showDay == dow) "${names[showDay]} • СЕГОДНЯ" else "${names[showDay]} • ДАЛЕЕ")
            v.setTextViewText(R.id.w_list, formatted)
            v.setTextViewText(R.id.w_status, status)
            v.setTextViewText(R.id.w_curr, curr)
            v.setTextViewText(R.id.w_next_time, nTime)
            v.setTextViewText(R.id.w_next_subj, nSubj)
            val piRefresh = PendingIntent.getBroadcast(ctx, 778, Intent(ctx, UrokiWidget::class.java).setAction("com.ykt.uroki.ACTION_TICK"), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
            val piOpen = PendingIntent.getActivity(ctx, 779, Intent(ctx, MainActivity::class.java), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
            v.setOnClickPendingIntent(R.id.w_left, piRefresh)
            v.setOnClickPendingIntent(R.id.w_right, piOpen)
            mgr.updateAppWidget(id, v)
            return nextWake
        }
    }
}
""")
