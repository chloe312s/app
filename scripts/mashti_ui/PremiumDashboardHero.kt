package com.v2ray.ang.ui.main

import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private val NeonLime = Color(0xFFD7FF00)
private val PanelBlack = Color(0xFF10120A)
private val MutedWhite = Color(0xFFA8AA9E)

@Composable
fun PremiumDashboardHero(
    displayText: String,
    isRunning: Boolean,
    onConnect: () -> Unit
) {
    val transition = rememberInfiniteTransition(label = "dashboard-power")
    val glow by transition.animateFloat(
        initialValue = 0.16f,
        targetValue = 0.42f,
        animationSpec = infiniteRepeatable(
            animation = tween(1600),
            repeatMode = RepeatMode.Reverse
        ),
        label = "dashboard-glow"
    )
    val accent = if (isRunning) NeonLime else Color(0xFFB8C0A2)

    Surface(
        modifier = Modifier
            .fillMaxWidth()
            .padding(horizontal = 16.dp, vertical = 10.dp),
        shape = RoundedCornerShape(30.dp),
        color = PanelBlack,
        border = BorderStroke(
            1.dp,
            Brush.linearGradient(
                listOf(Color.White.copy(alpha = 0.14f), accent.copy(alpha = 0.28f))
            )
        ),
        shadowElevation = 12.dp
    ) {
        Column(
            modifier = Modifier
                .background(
                    Brush.verticalGradient(
                        listOf(Color(0xFF1A1D0B), PanelBlack, Color(0xFF0B0D08))
                    )
                )
                .padding(horizontal = 22.dp, vertical = 20.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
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
                    color = accent.copy(alpha = 0.12f),
                    border = BorderStroke(1.dp, accent.copy(alpha = 0.34f))
                ) {
                    Row(
                        modifier = Modifier.padding(horizontal = 11.dp, vertical = 7.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Box(
                            Modifier
                                .size(6.dp)
                                .clip(CircleShape)
                                .background(accent)
                        )
                        Text(
                            text = if (isRunning) "PROTECTED" else "DISCONNECTED",
                            color = accent,
                            fontSize = 9.sp,
                            fontWeight = FontWeight.Bold,
                            letterSpacing = 0.8.sp,
                            modifier = Modifier.padding(start = 6.dp)
                        )
                    }
                }
            }

            Spacer(Modifier.size(18.dp))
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
                                listOf(
                                    accent.copy(alpha = 0.24f),
                                    accent.copy(alpha = 0.07f),
                                    Color.Transparent
                                )
                            )
                        )
                        .border(1.dp, accent.copy(alpha = 0.46f), CircleShape),
                    contentAlignment = Alignment.Center
                ) {
                    Box(
                        modifier = Modifier
                            .size(74.dp)
                            .clip(CircleShape)
                            .background(
                                Brush.linearGradient(
                                    listOf(
                                        if (isRunning) NeonLime else Color(0xFF3B4026),
                                        if (isRunning) Color(0xFFB7D900) else Color(0xFF24291A)
                                    )
                                )
                            )
                            .clickable(onClick = onConnect)
                            .semantics {
                                contentDescription = if (isRunning) "Disconnect VPN" else "Connect VPN"
                            },
                        contentAlignment = Alignment.Center
                    ) {
                        Text(
                            text = "⏻",
                            color = if (isRunning) Color(0xFF171A08) else Color.White,
                            fontSize = 38.sp,
                            fontWeight = FontWeight.Light
                        )
                    }
                }
            }
            Spacer(Modifier.size(14.dp))
            Text(
                text = if (isRunning) "You're secure." else "Secure. Fast. Stable.",
                color = Color.White,
                fontSize = 22.sp,
                fontWeight = FontWeight.Bold
            )
            Text(
                text = displayText.ifBlank { "Tap to connect to your private network" },
                color = MutedWhite,
                fontSize = 12.sp,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.padding(top = 6.dp)
            )
            Spacer(Modifier.size(12.dp))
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
