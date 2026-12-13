import os

def w(path, text):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.strip() + "\n")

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
        versionCode 1
        versionName "1.0"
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

w("app/src/main/AndroidManifest.xml", """
<manifest xmlns:android="http://android.com">
    <application
        android:label="Уроки"
        android:icon="@android:drawable/ic_menu_agenda"
        android:theme="@android:style/Theme.DeviceDefault.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
        <receiver android:name=".UrokiWidget" android:exported="true" android:label="Расписание уроков">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE"/>
            </intent-filter>
            <meta-data android:name="android.appwidget.provider" android:resource="@xml/widget_info"/>
        </receiver>
    </application>
</manifest>
""")

w("app/src/main/res/xml/widget_info.xml", """
<appwidget-provider xmlns:android="http://android.com"
    android:minWidth="250dp"
    android:minHeight="110dp"
    android:targetCellWidth="4"
    android:targetCellHeight="2"
    android:updatePeriodMillis="1800000"
    android:initialLayout="@layout/widget_uroki"
    android:resizeMode="horizontal|vertical"
    android:widgetCategory="home_screen"/>
""")

w("app/src/main/res/drawable/bg_widget_dark.xml", """
<shape xmlns:android="http://android.com">
    <solid android:color="#0C101C"/>
    <corners android:radius="22dp"/>
    <stroke android:width="1dp" android:color="#1E293B"/>
</shape>
""")

w("app/src/main/res/drawable/bg_widget_light.xml", """
<shape xmlns:android="http://android.com">
    <solid android:color="#F8FAFC"/>
    <corners android:radius="22dp"/>
    <stroke android:width="1dp" android:color="#CBD5E1"/>
</shape>
""")

w("app/src/main/res/drawable/bg_chip_dark.xml", """
<shape xmlns:android="http://android.com">
    <solid android:color="#151C2E"/>
    <corners android:radius="14dp"/>
</shape>
""")

w("app/src/main/res/drawable/bg_chip_light.xml", """
<shape xmlns:android="http://android.com">
    <solid android:color="#E2E8F0"/>
    <corners android:radius="14dp"/>
</shape>
""")
w("app/src/main/res/layout/widget_uroki.xml", """
<LinearLayout xmlns:android="http://android.com"
    android:id="@+id/w_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="horizontal"
    android:padding="14dp"
    android:background="@drawable/bg_widget_dark">

    <LinearLayout
        android:layout_width="0dp"
        android:layout_height="match_parent"
        android:layout_weight="1.15"
        android:orientation="vertical"
        android:paddingEnd="10dp">

        <TextView
            android:id="@+id/w_status"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="УРОКИ ЗАКОНЧИЛИСЬ"
            android:textSize="10sp"
            android:textStyle="bold"
            android:textColor="#3D7BFF"/>

        <TextView
            android:id="@+id/w_curr"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="3dp"
            android:text="❚❚ Уроков нет"
            android:textSize="17sp"
            android:textStyle="bold"
            android:maxLines="1"
            android:ellipsize="end"
            android:textColor="#FFFFFF"/>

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
                android:text="Завтра с 1 урока"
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
            android:layout_marginTop="4dp"
            android:lineSpacingExtra="2dp"
            android:text="1. Алгебра"
            android:textSize="11sp"
            android:maxLines="7"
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
    val days: Map<Int, List<String>>,
    val dark: Boolean,
    val accent: Int
)

object Parser {
    val DEF = \"\"\"
# Звонки
08:30-09:10
09:20-10:00
10:15-10:55
11:10-11:50
12:00-12:40
12:50-13:30

# Пн
Разговоры о важном | 12
Алгебра | 24
Русский язык | 18
Информатика | 31
Физика | 15

# Вт
Химия | 10
Алгебра | 24
Литература | 18
География | 22
История | 14

# Ср
Информатика | 31
Алгебра | 24
Физика | 15
Биология | 11
Английский | 27

# Чт
Русский язык | 18
Геометрия | 24
Обществознание | 14
Информатика | 31
Физра

# Пт
Алгебра | 24
Физика | 15
Литература | 18
История | 14
ОБЗР | 9

# Сб
-

# Тема: dark
# Цвет: #3D7BFF
\"\"\".trimIndent()

    private fun toMin(s: String): Int {
        val p = s.trim().split(":")
        return if (p.size == 2) (p[0].toIntOrNull() ?: 0) * 60 + (p[1].toIntOrNull() ?: 0) else -1
    }

    fun parse(raw: String): Sched {
        val bells = mutableListOf<Pair<Int, Int>>()
        val bStr = mutableListOf<String>()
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
            } else if (sec == "bells" && t.contains("-")) {
                val p = t.split("-")
                val a = toMin(p[0]); val b = toMin(p[1])
                if (a >= 0 && b >= 0) { bells.add(a to b); bStr.add(t) }
            } else if (mapDay.containsKey(sec)) {
                days[mapDay[sec]!!]?.add(t)
            }
        }
        return Sched(bells, bStr, days, dark, accent)
    }
}
""")
w("app/src/main/java/com/ykt/uroki/MainActivity.kt", """
package com.ykt.uroki
import android.app.Activity
import android.appwidget.AppWidgetManager
import android.content.ComponentName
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
            setPadding(44, 60, 44, 60)
        }
        val title = TextView(this).apply {
            text = "Расписание уроков"
            textSize = 24f
            setTextColor(Color.WHITE)
        }
        val tip = TextView(this).apply {
            text = "Зажми пустое место на экране -> Виджеты -> Уроки.\\nКабинет через | (Алгебра | 24), окно через -."
            textSize = 13f
            setTextColor(Color.parseColor("#94A3B8"))
            setPadding(0, 12, 0, 24)
        }
        val edit = EditText(this).apply {
            setText(prefs.getString("raw", Parser.DEF))
            setTextColor(Color.WHITE)
            setBackgroundColor(Color.parseColor("#111827"))
            textSize = 15f
            setPadding(32, 32, 32, 32)
        }
        val btnSave = Button(this).apply {
            text = "Сохранить"
            setOnClickListener {
                prefs.edit().putString("raw", edit.text.toString()).apply()
                UrokiWidget.refreshAll(this@MainActivity)
                Toast.makeText(this@MainActivity, "Расписание и виджет обновлены!", Toast.LENGTH_SHORT).show()
            }
        }
        val btnReset = Button(this).apply {
            text = "Вернуть исходное расписание"
            setOnClickListener {
                edit.setText(Parser.DEF)
                prefs.edit().putString("raw", Parser.DEF).apply()
                UrokiWidget.refreshAll(this@MainActivity)
            }
        }
        box.addView(title); box.addView(tip); box.addView(edit); box.addView(btnSave); box.addView(btnReset)
        scroll.addView(box)
        setContentView(scroll)
    }
}
""")

w("app/src/main/java/com/ykt/uroki/UrokiWidget.kt", """
package com.ykt.uroki
import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.*
import android.graphics.Color
import android.widget.RemoteViews
import java.util.Calendar

class UrokiWidget : AppWidgetProvider() {
    override fun onUpdate(ctx: Context, mgr: AppWidgetManager, ids: IntArray) {
        for (id in ids) render(ctx, mgr, id)
    }
    companion object {
        fun refreshAll(ctx: Context) {
            val mgr = AppWidgetManager.getInstance(ctx)
            val ids = mgr.getAppWidgetIds(ComponentName(ctx, UrokiWidget::class.java))
            for (id in ids) render(ctx, mgr, id)
        }
        fun render(ctx: Context, mgr: AppWidgetManager, id: Int) {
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
            val names = arrayOf("", "ПН", "ВТ", "СР", "ЧТ", "ПТ", "СБ", "ВС")
            val now = cal.get(Calendar.HOUR_OF_DAY) * 60 + cal.get(Calendar.MINUTE)
            val today = s.days[dow].orEmpty().filter { it != "-" }
            var showDay = dow
            var status = "УРОКИ ЗАКОНЧИЛИСЬ"
            var curr = "❚❚ Уроков нет"
            var nTime = "Свободное время"
            var nSubj = "Отдыхай"

            val rawToday = s.days[dow].orEmpty()
            var activeFound = false
            for (i in rawToday.indices) {
                val subj = rawToday[i].replace("|", " • каб.")
                if (subj == "-" || i >= s.bells.size) continue
                val (st, en) = s.bells[i]
                if (now in st..en) {
                    status = "СЕЙЧАС УРОК (до ${s.bellStr[i].substringAfter("-")})"
                    curr = subj
                    val nxt = (i + 1 until rawToday.size).firstOrNull { rawToday[it] != "-" }
                    if (nxt != null && nxt < s.bells.size) {
                        nTime = "Далее в ${s.bellStr[nxt].substringBefore("-")}"
                        nSubj = rawToday[nxt].replace("|", " • каб.")
                    } else { nTime = "После этого"; nSubj = "Домой!" }
                    activeFound = true; break
                } else if (now < st) {
                    status = if (i == 0) "ДО УРОКОВ" else "ПЕРЕМЕНА"
                    curr = if (i == 0) "Скоро старт" else "Перерыв"
                    nTime = "Следующий в ${s.bellStr[i].substringBefore("-")}"
                    nSubj = subj
                    activeFound = true; break
                }
            }
            if (!activeFound || today.isEmpty()) {
                for (add in 1..7) {
                    val nd = (dow - 1 + add) % 7 + 1
                    val nl = s.days[nd].orEmpty().filter { it != "-" }
                    if (nl.isNotEmpty()) {
                        showDay = nd
                        val t0 = s.bellStr.firstOrNull()?.substringBefore("-") ?: "08:30"
                        nTime = "${names[nd]} в $t0"
                        nSubj = nl.first().replace("|", " • каб.")
                        break
                    }
                }
            }
            val listItems = s.days[showDay].orEmpty()
            val formatted = if (listItems.isEmpty()) "Выходной" else listItems.mapIndexed { idx, it -> "${idx + 1}. ${it.replace("|", " ·")}" }.joinToString("\\n")
            v.setTextViewText(R.id.w_day, names[showDay])
            v.setTextViewText(R.id.w_list, formatted)
            v.setTextViewText(R.id.w_status, status)
            v.setTextViewText(R.id.w_curr, curr)
            v.setTextViewText(R.id.w_next_time, nTime)
            v.setTextViewText(R.id.w_next_subj, nSubj)

            val pi = PendingIntent.getActivity(ctx, 0, Intent(ctx, MainActivity::class.java), PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
            v.setOnClickPendingIntent(R.id.w_root, pi)
            mgr.updateAppWidget(id, v)
        }
    }
}
""")

ns = "http://" + "schemas." + "android." + "com/apk/" + "res/android"
for root, _, files in os.walk("app/src/main"):
    for fn in files:
        if fn.endswith(".xml"):
            p = os.path.join(root, fn)
            txt = open(p, encoding="utf-8").read().replace("http://android.com", ns)
            open(p, "w", encoding="utf-8").write(txt)
            
          
