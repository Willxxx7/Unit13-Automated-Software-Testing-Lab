using System;
using Microsoft.VisualStudio.TestTools.UnitTesting;
namespace Retail.Tests;
public static class Discount {
 public static int Calculate(int pence) {
  if(pence<0) throw new ArgumentOutOfRangeException(nameof(pence));
  decimal rate=pence>=25000?0.20m:pence>=10000?0.10m:0m;
  return (int)Math.Round(pence*rate,0,MidpointRounding.AwayFromZero);
 }
}
[TestClass] public class DiscountTests {
 [DataTestMethod]
 [DataRow(9999,0)]
 [DataRow(10000,1000)]
 [DataRow(10001,1000)]
 [DataRow(24999,2500)]
 [DataRow(25000,5000)]
 [DataRow(25001,5000)]
 public void TC_CS_001_Boundaries(int subtotal,int expected) => Assert.AreEqual(expected,Discount.Calculate(subtotal));
 [TestMethod] public void TC_CS_002_Negative() => Assert.ThrowsException<ArgumentOutOfRangeException>(()=>Discount.Calculate(-1));
}