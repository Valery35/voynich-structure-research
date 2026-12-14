#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
// partition weights, scaled each 500-unit chunk by using long double
extern "C" void solve(int n, int *x, int K, double *table, double *boundary,
                      double *prob) {
  vector<long double> a(n + 1), b(n + 1);
  a[0] = b[n] = 1;
  for (int pass = 0; pass < 3; pass++)
    for (int t = 0; t < n; t++) {
      int i = pass == 1 ? n - 1 - t : t;
      double like[3] = {1, 1, 1};
      int m = 0;
      for (int j = i + 1; j <= min(n, i + 40); j++) {
        int u = x[j - 1];
        if (u == -2)
          m++;
        if (u >= 0) {
          m++;
          for (int c = 0; c < K; c++)
            like[c] *= (u == c ? .98 : .02 / (K - 1));
        }
        if (m > 20)
          break;
        double *w = table + ((j - i) * 21 + m) * 3;
        double total = 0;
        for (int c = 0; c < K; c++)
          total += w[c] * like[c];
        if (pass == 0)
          a[j] += a[i] * total;
        if (pass == 1)
          b[i] += b[j] * total;
        if (pass == 2 && m && total > 0) {
          double norm = double(a[i] * b[j + 0] / a[n]);
          for (int p = i; p < j; p++)
            if (x[p] >= 0)
              for (int c = 0; c < K; c++)
                prob[p * 3 + c] +=
                    norm * w[c] * like[c] / (x[p] == c ? .98 : .02 / (K - 1));
        }
      }
    }
  for (int i = 1; i <= n; i++)
    boundary[i - 1] = double(a[i] * b[i] / a[n]);
}
