package com.v2ray.ang.ui.main

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.togetherWith
import androidx.compose.animation.animateContentSize
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
import androidx.compose.animation.scaleOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.draw.scale
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL

private val ElectricBlue = Color(0xFF526BFF)
private val PanelNavy = Color(0xFF101733)
private val MutedWhite = Color(0xFFAAB4D1)

private data class ExitLocation(
    val country: String,
    val countryCode: String,
    val ip: String
)

private fun countryFlag(code: String): String {
    val normalized = code.trim().uppercase()
    if (normalized.length != 2 || normalized.any { it !in 'A'..'Z' }) return "🌐"
    return normalized.map { letter ->
        String(Character.toChars(0x1F1E6 + letter.code - 'A'.code))
    }.joinToString("")
}

private fun fetchExitLocation(): ExitLocation? {
    var connection: HttpURLConnection? = null
    return try {
        connection = (URL("https://ipwho.is/").openConnection() as HttpURLConnection).apply {
            connectTimeout = 4500
            readTimeout = 4500
            requestMethod = "GET"
            setRequestProperty("Accept", "application/json")
            setRequestProperty("User-Agent", "MashtiNetwork/1.0")
        }
        if (connection.responseCode !in 200..299) return null
        val json = JSONObject(connection.inputStream.bufferedReader().use { it.readText() })
        if (!json.optBoolean("success", false)) return null
        val country = json.optString("country").takeIf { it.isNotBlank() } ?: return null
        ExitLocation(
            country = country,
            countryCode = json.optString("country_code"),
            ip = json.optString("ip")
        )
    } catch (_: Exception) {
        null
    } finally {
        connection?.disconnect()
    }
}

@Composable
fun PremiumDashboardHero(
    displayText: String,
    isRunning: Boolean,
    onConnect: () -> Unit
) {
    var exitLocation by remember { mutableStateOf<ExitLocation?>(null) }
    var locationChecked by remember { mutableStateOf(false) }
    var locationRefreshKey by remember { mutableStateOf(0) }

    LaunchedEffect(isRunning, locationRefreshKey) {
        exitLocation = null
        locationChecked = false
        if (isRunning) {
            exitLocation = withContext(Dispatchers.IO) { fetchExitLocation() }
            locationChecked = true
        }
    }

    val haptic = LocalHapticFeedback.current
    val interactionSource = remember { MutableInteractionSource() }
    val pressed by interactionSource.collectIsPressedAsState()
    val buttonScale by animateFloatAsState(
        targetValue = if (pressed) 0.91f else 1f,
        animationSpec = spring(dampingRatio = 0.58f, stiffness = 520f),
        label = "power-button-press"
    )
    val transition = rememberInfiniteTransition(label = "dashboard-power")
    val orbit by transition.animateFloat(
        initialValue = -18f,
        targetValue = 18f,
        animationSpec = infiniteRepeatable(animation = tween(5200), repeatMode = RepeatMode.Reverse),
        label = "ambient-orbit"
    )
    val glow by transition.animateFloat(
        initialValue = 0.16f,
        targetValue = 0.42f,
        animationSpec = infiniteRepeatable(
            animation = tween(1600),
            repeatMode = RepeatMode.Reverse
        ),
        label = "dashboard-glow"
    )
    val accent = if (isRunning) ElectricBlue else Color(0xFF9BA8CC)

    Surface(
        modifier = Modifier
            .fillMaxWidth()
            .widthIn(max = 620.dp)
            .padding(horizontal = 16.dp, vertical = 10.dp)
            .animateContentSize(),
        shape = RoundedCornerShape(30.dp),
        color = PanelNavy,
        border = BorderStroke(
            1.dp,
            Brush.linearGradient(
                listOf(Color.White.copy(alpha = 0.16f), accent.copy(alpha = 0.42f))
            )
        ),
        shadowElevation = 14.dp
    ) {
        Column(
            modifier = Modifier
                .background(
                    Brush.verticalGradient(
                        listOf(Color(0xFF1B2854), PanelNavy, Color(0xFF0B1024))
                    )
                )
                .padding(horizontal = 22.dp, vertical = 20.dp)
                .animateContentSize(),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Box(
                modifier = Modifier.fillMaxWidth().height(0.dp),
                contentAlignment = Alignment.TopEnd
            ) {
                Box(
                    modifier = Modifier
                        .offset { IntOffset(orbit.dp.roundToPx(), (-8).dp.roundToPx()) }
                        .size(118.dp)
                        .clip(CircleShape)
                        .background(Brush.radialGradient(listOf(accent.copy(alpha = 0.16f), Color.Transparent)))
                )
            }
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Column {
                    Text(
                        text = "MASHTI NETWORK",
                        color = Color.White,
                        fontSize = 12.sp,
                        fontWeight = FontWeight.Bold,
                        letterSpacing = 2.sp
                    )
                    Text(
                        text = "PRIVATE CONNECTION",
                        color = MutedWhite,
                        fontSize = 10.sp,
                        letterSpacing = 1.4.sp,
                        modifier = Modifier.padding(top = 4.dp)
                    )
                }
                Surface(
                    shape = RoundedCornerShape(50),
                    color = accent.copy(alpha = 0.14f),
                    border = BorderStroke(1.dp, accent.copy(alpha = 0.42f))
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 11.dp, vertical = 7.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Box(Modifier.size(6.dp).clip(CircleShape).background(accent))
                        Text(
                            text = if (isRunning) "PROTECTED" else "DISCONNECTED",
                            color = Color.White,
                            fontSize = 9.sp,
                            fontWeight = FontWeight.Bold,
                            letterSpacing = 0.8.sp,
                            modifier = Modifier.padding(start = 6.dp)
                        )
                    }
                }
            }

            Spacer(Modifier.size(14.dp))
            Text(
                text = if (isRunning) "Connected Time" else "Ready to connect",
                color = MutedWhite,
                fontSize = 12.sp
            )
            Spacer(Modifier.size(4.dp))
            Box(
                modifier = Modifier.size(124.dp),
                contentAlignment = Alignment.Center
            ) {
                Box(
                    modifier = Modifier
                        .size(116.dp)
                        .graphicsLayer {
                            alpha = if (isRunning) glow else 0.12f
                            scaleX = if (isRunning) 1.04f else 1f
                            scaleY = if (isRunning) 1.04f else 1f
                        }
                        .border(1.dp, accent, CircleShape)
                )
                Box(
                    modifier = Modifier
                        .size(96.dp)
                        .clip(CircleShape)
                        .background(
                            Brush.radialGradient(
                                listOf(accent.copy(alpha = 0.30f), accent.copy(alpha = 0.06f), Color.Transparent)
                            )
                        )
                        .border(1.dp, accent.copy(alpha = 0.55f), CircleShape),
                    contentAlignment = Alignment.Center
                ) {
                    Box(
                        modifier = Modifier
                            .size(74.dp)
                            .clip(CircleShape)
                            .background(
                                Brush.linearGradient(
                                    listOf(if (isRunning) Color(0xFF7187FF) else Color(0xFF34416D), PanelNavy)
                                )
                            )
                            .scale(buttonScale)
                            .clickable(interactionSource = interactionSource, indication = null) {
                                haptic.performHapticFeedback(HapticFeedbackType.LongPress)
                                onConnect()
                            }
                            .semantics {
                                contentDescription = if (isRunning) "Disconnect VPN" else "Connect VPN"
                            },
                        contentAlignment = Alignment.Center
                    ) {
                        Text("⏻", color = Color.White, fontSize = 38.sp, fontWeight = FontWeight.Light)
                    }
                }
            }
            AnimatedContent(
                targetState = isRunning,
                transitionSpec = {
                    fadeIn(tween(280)) + slideInVertically(initialOffsetY = { it / 4 }, animationSpec = tween(280)) togetherWith
                        fadeOut(tween(160)) + slideOutVertically(targetOffsetY = { -it / 5 }, animationSpec = tween(160))
                },
                label = "connection-headline"
            ) { connected ->
                Text(
                    text = if (connected) "You're connected" else "Secure. Fast. Stable.",
                    color = Color.White,
                    fontSize = 22.sp,
                    fontWeight = FontWeight.Bold
                )
            }
            Text(
                text = displayText.ifBlank { "Tap to connect to your private network" },
                color = MutedWhite,
                fontSize = 12.sp,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.padding(top = 6.dp)
            )

            AnimatedVisibility(
                visible = isRunning,
                enter = fadeIn(tween(420)) + slideInVertically(initialOffsetY = { it / 5 }, animationSpec = tween(420)) + scaleIn(initialScale = 0.96f, animationSpec = tween(420)),
                exit = fadeOut(tween(220)) + slideOutVertically(targetOffsetY = { it / 8 }, animationSpec = tween(220)) + scaleOut(targetScale = 0.98f, animationSpec = tween(220))
            ) {
                Spacer(Modifier.size(14.dp))
                Surface(
                    modifier = Modifier.fillMaxWidth(),
                    shape = RoundedCornerShape(18.dp),
                    color = Color.White.copy(alpha = 0.07f),
                    border = BorderStroke(1.dp, Color.White.copy(alpha = 0.08f))
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 14.dp, vertical = 12.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Text(
                            text = exitLocation?.let { countryFlag(it.countryCode) } ?: "🌐",
                            fontSize = 26.sp
                        )
                        Column(
                            modifier = Modifier.weight(1f).padding(start = 12.dp)
                        ) {
                            Text(
                                text = exitLocation?.country
                                    ?: if (locationChecked) "Location unavailable" else "Detecting exit country…",
                                color = Color.White,
                                fontSize = 14.sp,
                                fontWeight = FontWeight.SemiBold,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )
                            Text(
                                text = exitLocation?.ip ?: "Detected from your public IP",
                                color = MutedWhite,
                                fontSize = 11.sp,
                                maxLines = 1,
                                overflow = TextOverflow.Ellipsis
                            )
                        }
                        Text("●", color = Color(0xFF4DDBA2), fontSize = 10.sp)
                    }
                }
            }
            AnimatedVisibility(
                visible = isRunning,
                enter = fadeIn(tween(350)) + slideInVertically(initialOffsetY = { it / 3 }, animationSpec = tween(350)),
                exit = fadeOut(tween(180))
            ) {
                Row(
                    modifier = Modifier.fillMaxWidth().padding(top = 10.dp),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    Surface(
                        modifier = Modifier.weight(1f),
                        shape = RoundedCornerShape(14.dp),
                        color = Color.White.copy(alpha = 0.055f)
                    ) {
                        Column(Modifier.padding(11.dp)) {
                            Text("🔒  ENCRYPTED", color = Color.White, fontSize = 10.sp, fontWeight = FontWeight.SemiBold)
                            Text("Private tunnel", color = MutedWhite, fontSize = 10.sp, modifier = Modifier.padding(top = 3.dp))
                        }
                    }
                    Surface(
                        modifier = Modifier.weight(1f).clickable { locationRefreshKey++ },
                        shape = RoundedCornerShape(14.dp),
                        color = Color.White.copy(alpha = 0.055f)
                    ) {
                        Column(Modifier.padding(11.dp)) {
                            Text("↻  IP CHECK", color = Color.White, fontSize = 10.sp, fontWeight = FontWeight.SemiBold)
                            Text(if (locationChecked) "Refresh location" else "Checking route…", color = MutedWhite, fontSize = 10.sp, modifier = Modifier.padding(top = 3.dp))
                        }
                    }
                }
            }
            Spacer(Modifier.size(10.dp))
            Text(
                text = if (isRunning) "VPN CONNECTION ACTIVE" else "YOUR TRAFFIC IS NOT YET PROTECTED",
                color = accent,
                fontSize = 9.sp,
                fontWeight = FontWeight.SemiBold,
                letterSpacing = 1.1.sp
            )
        }
    }
}
