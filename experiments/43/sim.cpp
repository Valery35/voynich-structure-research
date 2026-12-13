#include <bits/stdc++.h>
using namespace std;
using Line = vector<string>;
struct Seg {
  int h;
  vector<Line> lines;
};
struct Group {
  int L, k;
  array<int, 5> n{};
  vector<array<int, 5>> cnt;
  Group(int l, int K) : L(l), k(K), cnt(l) {}
};
struct Counter {
  vector<Group> g;
  unordered_map<int, int> idx;
  int N = 0, longK = 0, reg = 0, step6 = 0;
  array<int, 6> den{}, hit{}, dy{};
  void block(string const &s, int h, int i, int j, const vector<int> &p,
             char mark) {
    int l = j - i, k = p.size();
    N++;
    if (l > 2) {
      den[h]++;
      den[5]++;
      int u = (mark == 'q' ? j - 2 : i + 2);
      if (s[u] == (mark == 'q' ? 'd' : 'q')) {
        hit[h]++;
        hit[5]++;
        if (s[u + 1] == 'y' && mark == 'q') {
          dy[h]++;
          dy[5]++;
        }
      }
    }
    if (k >= 3) {
      longK++;
      bool ok = true;
      for (int r = 2; r < k; r++)
        if (p[r] - p[r - 1] != p[1] - p[0])
          ok = false;
      if (ok) {
        reg++;
        step6 += p[1] - p[0] == 6;
      }
    }
    if (!k)
      return;
    auto it = idx.emplace(l * 100000 + k, g.size());
    if (it.second)
      g.emplace_back(l, k);
    auto &a = g[it.first->second];
    a.n[h]++;
    for (int x : p)
      a.cnt[x - i][h]++;
  }
  void output() {
    double num = 0, base = 0, np = 0, mid = 0, mid0 = 0, mp = 0, other = 0,
           other0 = 0;
    for (auto &a : g) {
      int l = a.L, k = a.k;
      long long pairs = 0;
      for (int h = 0; h < 5; h++)
        for (int t = h + 1; t < 5; t++)
          pairs += a.n[h] * a.n[t];
      if (!pairs)
        continue;
      np += pairs;
      base += pairs * double(k) / (l - 1);
      if (l >= 15) {
        mp += pairs;
        mid0 += pairs * double(k) * (l - 13) / ((l - 1.) * (l - 1.));
      }
      for (int i = 1; i < l; i++) {
        auto &c = a.cnt[i];
        long long m = 0;
        for (int h = 0; h < 5; h++)
          for (int t = h + 1; t < 5; t++)
            m += c[h] * c[t];
        num += double(m) / k;
        if (i >= 7 && l - i >= 7 && l >= 15)
          mid += double(m) / k;
      }
    }
    cout << '\t' << N << '\t' << np << '\t' << num / np << '\t' << base / np
         << '\t' << (num - base) / np << '\t' << mp << '\t' << mid / mp << '\t'
         << mid0 / mp << '\t' << (mid - mid0) / mp;
    for (int h = 0; h < 6; h++)
      cout << '\t' << double(hit[h]) / den[h];
    cout << '\t' << longK << '\t' << reg << '\t' << step6 << '\t'
         << double(reg) / longK << '\t' << double(step6) / longK << '\n';
  }
};
int main(int argc, char **argv) {
  mt19937 gen(43107);
  vector<Seg> data;
  string line, s, t;
  int h, g, last = -1;
  while (getline(cin, line)) {
    istringstream a(line);
    a >> g >> h;
    if (g != last)
      data.push_back({h - 1, {}});
    last = g;
    Line v;
    while (a >> t)
      v.push_back(t);
    data.back().lines.push_back(v);
  }
  cout
      << setprecision(12)
      << "run\tmark\tn\tpairs\toverlap\tuniform\tgap\tlongPairs\tmid\tmid0\tmid"
         "gap\th1\th2\th3\th4\th5\tall\tlongK\treg\tstep6\tperiodic\tperiod6\n";
  for (int r = 0; r <= atoi(argv[1]); r++) {
    Counter c[2];
    for (auto &seg : data) {
      s.clear();
      for (auto &v : seg.lines) {
        if (r)
          shuffle(v.begin(), v.end(), gen);
        for (auto &w : v)
          s += w;
      }
      int prev[2] = {-1, -1};
      vector<int> internal[2];
      for (int j = 0; j < (int)s.size(); j++) {
        if (s[j] != 'q' && s[j] != 'd')
          continue;
        int a = s[j] == 'd';
        if (prev[a] >= 0)
          c[a].block(s, seg.h, prev[a], j, internal[a], s[j]);
        prev[a] = j;
        internal[a].clear();
        internal[1 - a].push_back(j);
      }
    }
    for (int a : {0, 1}) {
      cout << r << '\t' << "qd"[a];
      c[a].output();
    }
  }
}
