package com.example.labact3_itew4.ui.theme

import android.content.res.Configuration
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import com.example.labact3_itew4.ui.components.KitButton
import com.example.labact3_itew4.ui.components.KitButtonStyle
import com.example.labact3_itew4.ui.components.KitCard
import com.example.labact3_itew4.ui.components.KitRatingBar
import com.example.labact3_itew4.ui.components.KitTextField
import com.example.labact3_itew4.ui.components.Status
import com.example.labact3_itew4.ui.components.StatusChip

@Preview(name = "Light", showBackground = true)
@Preview(name = "Dark", uiMode = Configuration.UI_MODE_NIGHT_YES, showBackground = true)
annotation class ThemePreviews

@ThemePreviews
@Composable
private fun KitButtonPreview() {
    AppTheme(dynamicColor = false) {
        Surface {
            Row(Modifier.padding(16.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                KitButton("Filled", onClick = {})
                KitButton("Tonal", onClick = {}, style = KitButtonStyle.Tonal)
                KitButton("Outlined", onClick = {}, style = KitButtonStyle.Outlined)
            }
        }
    }
}

@ThemePreviews
@Composable
private fun KitTextFieldPreview() {
    AppTheme(dynamicColor = false) {
        Surface {
            Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                KitTextField(value = "Juan", onValueChange = {}, label = "Normal")
                KitTextField(value = "Too long text...", onValueChange = {}, label = "Error", errorMessage = "Maximum 20 characters")
            }
        }
    }
}

@ThemePreviews
@Composable
private fun StatusChipPreview() {
    AppTheme(dynamicColor = false) {
        Surface {
            Row(Modifier.padding(16.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                StatusChip(status = Status.Pending)
                StatusChip(status = Status.Active)
                StatusChip(status = Status.Done)
            }
        }
    }
}

@ThemePreviews
@Composable
private fun KitCardPreview() {
    AppTheme(dynamicColor = false) {
        Surface {
            Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                KitCard(title = "Collapsed Card", subtitle = "Tap to expand", expanded = false, onExpandedChange = {}) {
                    // empty details for preview
                }
                KitCard(title = "Expanded Card", subtitle = "Tap to collapse", expanded = true, onExpandedChange = {}) {
                    Text("Details content here")
                }
            }
        }
    }
}

@ThemePreviews
@Composable
private fun KitRatingBarPreview() {
    AppTheme(dynamicColor = false) {
        Surface {
            KitRatingBar(rating = 3, onRatingChange = {}, modifier = Modifier.padding(16.dp))
        }
    }
}
