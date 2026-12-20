# CQL #1986 revised diff

December 20, 2026. This is the revised #1986 diff after independent code review. Nothing has been submitted.

**Repository:** https://github.com/cqframework/clinical_quality_language  
**Issue:** https://github.com/cqframework/clinical_quality_language/issues/1986  
**Base:** `main` at `095c71b0c0b953015d2c790a57f1b7179087d4e3`

Range validation for division is limited to Decimal/Decimal. Quantity/Quantity and Quantity/Decimal division keep the existing `divideHelper` behavior. Regression tests check that quantity overflow matches clean `main`.

```diff
diff --git a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/AddEvaluator.kt b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/AddEvaluator.kt
index b249320..f96c4f1 100644
--- a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/AddEvaluator.kt
+++ b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/AddEvaluator.kt
@@ -36,7 +36,7 @@ object AddEvaluator {
         } else if (left is Long && right is Long) {
             return CheckedArithmetic.add(left.value, right.value)?.toCqlLong()
         } else if (left is Decimal && right is Decimal) {
-            return DecimalHelper.verifyPrecision(left.value.add(right.value), null).toCqlDecimal()
+            return DecimalHelper.validateDecimal(left.value.add(right.value), null)?.toCqlDecimal()
         } else if (left is Quantity && right is Quantity) {
             return computeWithConvertedUnits(
                 left,
diff --git a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/DivideEvaluator.kt b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/DivideEvaluator.kt
index a086279..21c9bdd 100644
--- a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/DivideEvaluator.kt
+++ b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/DivideEvaluator.kt
@@ -48,7 +48,8 @@ object DivideEvaluator {
         }
 
         if (left is Decimal && right is Decimal) {
-            return divideHelper(left, right, state)
+            val quotient = divideHelper(left, right, state) ?: return null
+            return DecimalHelper.validateDecimal(quotient.value, null)?.toCqlDecimal()
         } else if (left is Quantity && right is Quantity) {
             val leftValue = left.value!!
             val leftUnit = left.unit!!
diff --git a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/MultiplyEvaluator.kt b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/MultiplyEvaluator.kt
index 63d0e9c..a50456d 100644
--- a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/MultiplyEvaluator.kt
+++ b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/MultiplyEvaluator.kt
@@ -47,8 +47,8 @@ object MultiplyEvaluator {
         } else if (left is Long && right is Long) {
             return CheckedArithmetic.multiply(left.value, right.value)?.toCqlLong()
         } else if (left is Decimal && right is Decimal) {
-            return DecimalHelper.verifyPrecision(left.value.multiply(right.value), null)
-                .toCqlDecimal()
+            return DecimalHelper.validateDecimal(left.value.multiply(right.value), null)
+                ?.toCqlDecimal()
         } else if (left is Quantity && right is Quantity) {
             val leftValue = left.value!!
             val leftUnit = left.unit!!
diff --git a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/SubtractEvaluator.kt b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/SubtractEvaluator.kt
index bd57ecf..7b09f11 100644
--- a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/SubtractEvaluator.kt
+++ b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/SubtractEvaluator.kt
@@ -7,6 +7,7 @@ import org.opencds.cqf.cql.engine.runtime.BaseTemporal
 import org.opencds.cqf.cql.engine.runtime.Date
 import org.opencds.cqf.cql.engine.runtime.DateTime
 import org.opencds.cqf.cql.engine.runtime.Decimal
+import org.opencds.cqf.cql.engine.runtime.DecimalHelper
 import org.opencds.cqf.cql.engine.runtime.Integer
 import org.opencds.cqf.cql.engine.runtime.Interval
 import org.opencds.cqf.cql.engine.runtime.Long
@@ -80,7 +81,8 @@ object SubtractEvaluator {
         } else if (left is Long && right is Long) {
             return CheckedArithmetic.subtract(left.value, right.value)?.toCqlLong()
         } else if (left is Decimal && right is Decimal) {
-            return left.value.subtract(right.value).toCqlDecimal()
+            return DecimalHelper.validateDecimal(left.value.subtract(right.value), null)
+                ?.toCqlDecimal()
         } else if (left is Quantity && right is Quantity) {
             return computeWithConvertedUnits(
                 left,
diff --git a/engine/src/commonTest/kotlin/org/opencds/cqf/cql/engine/elm/executing/DecimalOverflowTest.kt b/engine/src/commonTest/kotlin/org/opencds/cqf/cql/engine/elm/executing/DecimalOverflowTest.kt
new file mode 100644
index 0000000..433ef0c
--- /dev/null
+++ b/engine/src/commonTest/kotlin/org/opencds/cqf/cql/engine/elm/executing/DecimalOverflowTest.kt
@@ -0,0 +1,83 @@
+package org.opencds.cqf.cql.engine.elm.executing
+
+import kotlin.test.Test
+import kotlin.test.assertEquals
+import kotlin.test.assertNull
+import org.cqframework.cql.shared.BigDecimal
+import org.opencds.cqf.cql.engine.runtime.Quantity
+import org.opencds.cqf.cql.engine.runtime.toCqlDecimal
+import org.opencds.cqf.cql.engine.runtime.toCqlList
+
+class DecimalOverflowTest {
+    private val max = BigDecimal("99999999999999999999.99999999").toCqlDecimal()
+    private val min = BigDecimal("-99999999999999999999.99999999").toCqlDecimal()
+
+    @Test
+    fun addOverflowIsNull() {
+        assertNull(AddEvaluator.add(max, BigDecimal("1.0").toCqlDecimal(), null))
+        assertEquals(
+            BigDecimal("2.0").toCqlDecimal(),
+            AddEvaluator.add(
+                BigDecimal("1.0").toCqlDecimal(),
+                BigDecimal("1.0").toCqlDecimal(),
+                null,
+            ),
+        )
+    }
+
+    @Test
+    fun subtractOverflowIsNull() {
+        assertNull(SubtractEvaluator.subtract(min, BigDecimal("1.0").toCqlDecimal(), null))
+    }
+
+    @Test
+    fun multiplyOverflowIsNull() {
+        assertNull(MultiplyEvaluator.multiply(max, BigDecimal("2.0").toCqlDecimal(), null))
+    }
+
+    @Test
+    fun divideOverflowIsNull() {
+        assertNull(DivideEvaluator.divide(max, BigDecimal("0.5").toCqlDecimal(), null))
+    }
+
+    @Test
+    fun sumOverflowIsNull() {
+        val one = BigDecimal("1.0").toCqlDecimal()
+        assertNull(SumEvaluator.sum(listOf(max, one).toCqlList(), null))
+        assertEquals(
+            BigDecimal("3.0").toCqlDecimal(),
+            SumEvaluator.sum(
+                listOf(BigDecimal("1.0").toCqlDecimal(), BigDecimal("2.0").toCqlDecimal())
+                    .toCqlList(),
+                null,
+            ),
+        )
+    }
+
+    @Test
+    fun operandsAfterOverflowStayNull() {
+        val one = BigDecimal("1.0").toCqlDecimal()
+        assertNull(SumEvaluator.sum(listOf(max, one, one).toCqlList(), null))
+        val overflowed = AddEvaluator.add(max, one, null)
+        assertNull(overflowed)
+        assertNull(AddEvaluator.add(overflowed, one, null))
+    }
+
+    @Test
+    fun quantityDivisionOverflowIsUnchanged() {
+        val maxValue = BigDecimal("99999999999999999999.99999999")
+        val expected = BigDecimal("199999999999999999999.99999998")
+        val half = BigDecimal("0.5").toCqlDecimal()
+
+        val quantityDecimal =
+            DivideEvaluator.divide(Quantity(maxValue, "mg"), half, null) as Quantity
+        assertEquals(expected, quantityDecimal.value)
+        assertEquals("mg", quantityDecimal.unit)
+
+        val quantityQuantity =
+            DivideEvaluator.divide(Quantity(maxValue, "mg"), Quantity(BigDecimal("0.5"), "1"), null)
+                as Quantity
+        assertEquals(expected, quantityQuantity.value)
+        assertEquals("mg", quantityQuantity.unit)
+    }
+}
```
