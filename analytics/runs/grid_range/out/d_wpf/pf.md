# Grid 1h / 4h, часть 5 — портфельные цепочки (слои капитала) (d_wpf)

Стейк (маржа) 100 USDT на ногу при любом плече; IS 2022–2025, 2026 — один взгляд (входы до 13.10.2026); стенд slip 0.02 % × 2, ft — freqtrade без проскальзывания.
K2′ = пик маржи + 2 × DD эквити (часовой, с открытыми ногами); ликвидации — модель path (уровень ближе стопа — ликвидация, потеря маржи ноги).

Ряды: `K1c` = {"tf": "2h", "nodes": "d_0a", "node": 0, "years": "2022-2026"}; `N1c` = {"tf": "2h", "nodes": "d_0a", "node": 1, "years": "2022-2026"}; `N1bc` = {"tf": "2h", "nodes": "d_4a", "node": 0, "years": "2022-2026"}; `op_K1` = {"post": "stand:d_0a:0", "tf": "2h", "stop_from": "K1c"}; `op_N1` = {"post": "stand:d_0a:1", "tf": "2h", "stop_from": "N1c"}; `op_N1b` = {"post": "stand:d_4as:0", "tf": "2h", "stop_from": "N1bc"}; `w999` = {"post": "stand:d_wdraw:999", "tf": "2h", "stop_from": "K1c"}; `w1999` = {"post": "stand:d_wdraw:1999", "tf": "2h", "stop_from": "K1c"}; `w2999` = {"post": "stand:d_wdraw:2999", "tf": "2h", "stop_from": "K1c"}; `w3999` = {"post": "stand:d_wdraw:3999", "tf": "2h", "stop_from": "K1c"}; `w4999` = {"post": "stand:d_wdraw:4999", "tf": "2h", "stop_from": "K1c"}; `w5999` = {"post": "stand:d_wdraw:5999", "tf": "2h", "stop_from": "N1c"}; `w6000` = {"post": "stand:d_wdraw:6000", "tf": "2h", "stop_from": "N1c"}; `w6001` = {"post": "stand:d_wdraw:6001", "tf": "2h", "stop_from": "N1c"}; `w6002` = {"post": "stand:d_wdraw:6002", "tf": "2h", "stop_from": "N1c"}; `w6003` = {"post": "stand:d_wdraw:6003", "tf": "2h", "stop_from": "N1c"}; `w6004` = {"post": "stand:d_wdraw:6004", "tf": "2h", "stop_from": "N1c"}; `w6005` = {"post": "stand:d_wdraw:6005", "tf": "2h", "stop_from": "N1c"}; `w6006` = {"post": "stand:d_wdraw:6006", "tf": "2h", "stop_from": "N1c"}; `w6007` = {"post": "stand:d_wdraw:6007", "tf": "2h", "stop_from": "N1c"}; `w6008` = {"post": "stand:d_wdraw:6008", "tf": "2h", "stop_from": "N1c"}; `w6009` = {"post": "stand:d_wdraw:6009", "tf": "2h", "stop_from": "N1c"}; `w6010` = {"post": "stand:d_wdraw:6010", "tf": "2h", "stop_from": "N1c"}; `w6011` = {"post": "stand:d_wdraw:6011", "tf": "2h", "stop_from": "N1c"}; `w6012` = {"post": "stand:d_wdraw:6012", "tf": "2h", "stop_from": "N1c"}; `w6013` = {"post": "stand:d_wdraw:6013", "tf": "2h", "stop_from": "N1c"}; `w6014` = {"post": "stand:d_wdraw:6014", "tf": "2h", "stop_from": "N1c"}; `w6015` = {"post": "stand:d_wdraw:6015", "tf": "2h", "stop_from": "N1c"}; `w6016` = {"post": "stand:d_wdraw:6016", "tf": "2h", "stop_from": "N1c"}; `w6017` = {"post": "stand:d_wdraw:6017", "tf": "2h", "stop_from": "N1c"}; `w6018` = {"post": "stand:d_wdraw:6018", "tf": "2h", "stop_from": "N1c"}; `w6019` = {"post": "stand:d_wdraw:6019", "tf": "2h", "stop_from": "N1c"}; `w6020` = {"post": "stand:d_wdraw:6020", "tf": "2h", "stop_from": "N1c"}; `w6021` = {"post": "stand:d_wdraw:6021", "tf": "2h", "stop_from": "N1c"}; `w6022` = {"post": "stand:d_wdraw:6022", "tf": "2h", "stop_from": "N1c"}; `w6023` = {"post": "stand:d_wdraw:6023", "tf": "2h", "stop_from": "N1c"}; `w6024` = {"post": "stand:d_wdraw:6024", "tf": "2h", "stop_from": "N1c"}; `w6025` = {"post": "stand:d_wdraw:6025", "tf": "2h", "stop_from": "N1c"}; `w6026` = {"post": "stand:d_wdraw:6026", "tf": "2h", "stop_from": "N1c"}; `w6027` = {"post": "stand:d_wdraw:6027", "tf": "2h", "stop_from": "N1c"}; `w6028` = {"post": "stand:d_wdraw:6028", "tf": "2h", "stop_from": "N1c"}; `w6029` = {"post": "stand:d_wdraw:6029", "tf": "2h", "stop_from": "N1c"}; `w6030` = {"post": "stand:d_wdraw:6030", "tf": "2h", "stop_from": "N1c"}; `w6031` = {"post": "stand:d_wdraw:6031", "tf": "2h", "stop_from": "N1c"}; `w6032` = {"post": "stand:d_wdraw:6032", "tf": "2h", "stop_from": "N1c"}; `w6033` = {"post": "stand:d_wdraw:6033", "tf": "2h", "stop_from": "N1c"}; `w6034` = {"post": "stand:d_wdraw:6034", "tf": "2h", "stop_from": "N1c"}; `w6035` = {"post": "stand:d_wdraw:6035", "tf": "2h", "stop_from": "N1c"}; `w6036` = {"post": "stand:d_wdraw:6036", "tf": "2h", "stop_from": "N1c"}; `w6037` = {"post": "stand:d_wdraw:6037", "tf": "2h", "stop_from": "N1c"}; `w6038` = {"post": "stand:d_wdraw:6038", "tf": "2h", "stop_from": "N1c"}; `w6039` = {"post": "stand:d_wdraw:6039", "tf": "2h", "stop_from": "N1c"}; `w6040` = {"post": "stand:d_wdraw:6040", "tf": "2h", "stop_from": "N1c"}; `w6041` = {"post": "stand:d_wdraw:6041", "tf": "2h", "stop_from": "N1c"}; `w6042` = {"post": "stand:d_wdraw:6042", "tf": "2h", "stop_from": "N1c"}; `w6043` = {"post": "stand:d_wdraw:6043", "tf": "2h", "stop_from": "N1c"}; `w6044` = {"post": "stand:d_wdraw:6044", "tf": "2h", "stop_from": "N1c"}; `w6045` = {"post": "stand:d_wdraw:6045", "tf": "2h", "stop_from": "N1c"}; `w6046` = {"post": "stand:d_wdraw:6046", "tf": "2h", "stop_from": "N1c"}; `w6047` = {"post": "stand:d_wdraw:6047", "tf": "2h", "stop_from": "N1c"}; `w6048` = {"post": "stand:d_wdraw:6048", "tf": "2h", "stop_from": "N1c"}; `w6049` = {"post": "stand:d_wdraw:6049", "tf": "2h", "stop_from": "N1c"}; `w6050` = {"post": "stand:d_wdraw:6050", "tf": "2h", "stop_from": "N1c"}; `w6051` = {"post": "stand:d_wdraw:6051", "tf": "2h", "stop_from": "N1c"}; `w6052` = {"post": "stand:d_wdraw:6052", "tf": "2h", "stop_from": "N1c"}; `w6053` = {"post": "stand:d_wdraw:6053", "tf": "2h", "stop_from": "N1c"}; `w6054` = {"post": "stand:d_wdraw:6054", "tf": "2h", "stop_from": "N1c"}; `w6055` = {"post": "stand:d_wdraw:6055", "tf": "2h", "stop_from": "N1c"}; `w6056` = {"post": "stand:d_wdraw:6056", "tf": "2h", "stop_from": "N1c"}; `w6057` = {"post": "stand:d_wdraw:6057", "tf": "2h", "stop_from": "N1c"}; `w6058` = {"post": "stand:d_wdraw:6058", "tf": "2h", "stop_from": "N1c"}; `w6059` = {"post": "stand:d_wdraw:6059", "tf": "2h", "stop_from": "N1c"}; `w6060` = {"post": "stand:d_wdraw:6060", "tf": "2h", "stop_from": "N1c"}; `w6061` = {"post": "stand:d_wdraw:6061", "tf": "2h", "stop_from": "N1c"}; `w6062` = {"post": "stand:d_wdraw:6062", "tf": "2h", "stop_from": "N1c"}; `w6063` = {"post": "stand:d_wdraw:6063", "tf": "2h", "stop_from": "N1c"}; `w6064` = {"post": "stand:d_wdraw:6064", "tf": "2h", "stop_from": "N1c"}; `w6065` = {"post": "stand:d_wdraw:6065", "tf": "2h", "stop_from": "N1c"}; `w6066` = {"post": "stand:d_wdraw:6066", "tf": "2h", "stop_from": "N1c"}; `w6067` = {"post": "stand:d_wdraw:6067", "tf": "2h", "stop_from": "N1c"}; `w6068` = {"post": "stand:d_wdraw:6068", "tf": "2h", "stop_from": "N1c"}; `w6069` = {"post": "stand:d_wdraw:6069", "tf": "2h", "stop_from": "N1c"}; `w6070` = {"post": "stand:d_wdraw:6070", "tf": "2h", "stop_from": "N1c"}; `w6071` = {"post": "stand:d_wdraw:6071", "tf": "2h", "stop_from": "N1c"}; `w6072` = {"post": "stand:d_wdraw:6072", "tf": "2h", "stop_from": "N1c"}; `w6073` = {"post": "stand:d_wdraw:6073", "tf": "2h", "stop_from": "N1c"}; `w6074` = {"post": "stand:d_wdraw:6074", "tf": "2h", "stop_from": "N1c"}; `w6075` = {"post": "stand:d_wdraw:6075", "tf": "2h", "stop_from": "N1c"}; `w6076` = {"post": "stand:d_wdraw:6076", "tf": "2h", "stop_from": "N1c"}; `w6077` = {"post": "stand:d_wdraw:6077", "tf": "2h", "stop_from": "N1c"}; `w6078` = {"post": "stand:d_wdraw:6078", "tf": "2h", "stop_from": "N1c"}; `w6079` = {"post": "stand:d_wdraw:6079", "tf": "2h", "stop_from": "N1c"}; `w6080` = {"post": "stand:d_wdraw:6080", "tf": "2h", "stop_from": "N1c"}; `w6081` = {"post": "stand:d_wdraw:6081", "tf": "2h", "stop_from": "N1c"}; `w6082` = {"post": "stand:d_wdraw:6082", "tf": "2h", "stop_from": "N1c"}; `w6083` = {"post": "stand:d_wdraw:6083", "tf": "2h", "stop_from": "N1c"}; `w6084` = {"post": "stand:d_wdraw:6084", "tf": "2h", "stop_from": "N1c"}; `w6085` = {"post": "stand:d_wdraw:6085", "tf": "2h", "stop_from": "N1c"}; `w6086` = {"post": "stand:d_wdraw:6086", "tf": "2h", "stop_from": "N1c"}; `w6087` = {"post": "stand:d_wdraw:6087", "tf": "2h", "stop_from": "N1c"}; `w6088` = {"post": "stand:d_wdraw:6088", "tf": "2h", "stop_from": "N1c"}; `w6089` = {"post": "stand:d_wdraw:6089", "tf": "2h", "stop_from": "N1c"}; `w6090` = {"post": "stand:d_wdraw:6090", "tf": "2h", "stop_from": "N1c"}; `w6091` = {"post": "stand:d_wdraw:6091", "tf": "2h", "stop_from": "N1c"}; `w6092` = {"post": "stand:d_wdraw:6092", "tf": "2h", "stop_from": "N1c"}; `w6093` = {"post": "stand:d_wdraw:6093", "tf": "2h", "stop_from": "N1c"}; `w6094` = {"post": "stand:d_wdraw:6094", "tf": "2h", "stop_from": "N1c"}; `w6095` = {"post": "stand:d_wdraw:6095", "tf": "2h", "stop_from": "N1c"}; `w6096` = {"post": "stand:d_wdraw:6096", "tf": "2h", "stop_from": "N1c"}; `w6097` = {"post": "stand:d_wdraw:6097", "tf": "2h", "stop_from": "N1c"}; `w6098` = {"post": "stand:d_wdraw:6098", "tf": "2h", "stop_from": "N1c"}; `w6099` = {"post": "stand:d_wdraw:6099", "tf": "2h", "stop_from": "N1c"}; `w6100` = {"post": "stand:d_wdraw:6100", "tf": "2h", "stop_from": "N1c"}; `w6101` = {"post": "stand:d_wdraw:6101", "tf": "2h", "stop_from": "N1c"}; `w6102` = {"post": "stand:d_wdraw:6102", "tf": "2h", "stop_from": "N1c"}; `w6103` = {"post": "stand:d_wdraw:6103", "tf": "2h", "stop_from": "N1c"}; `w6104` = {"post": "stand:d_wdraw:6104", "tf": "2h", "stop_from": "N1c"}; `w6105` = {"post": "stand:d_wdraw:6105", "tf": "2h", "stop_from": "N1c"}; `w6106` = {"post": "stand:d_wdraw:6106", "tf": "2h", "stop_from": "N1c"}; `w6107` = {"post": "stand:d_wdraw:6107", "tf": "2h", "stop_from": "N1c"}; `w6108` = {"post": "stand:d_wdraw:6108", "tf": "2h", "stop_from": "N1c"}; `w6109` = {"post": "stand:d_wdraw:6109", "tf": "2h", "stop_from": "N1c"}; `w6110` = {"post": "stand:d_wdraw:6110", "tf": "2h", "stop_from": "N1c"}; `w6111` = {"post": "stand:d_wdraw:6111", "tf": "2h", "stop_from": "N1c"}; `w6112` = {"post": "stand:d_wdraw:6112", "tf": "2h", "stop_from": "N1c"}; `w6113` = {"post": "stand:d_wdraw:6113", "tf": "2h", "stop_from": "N1c"}; `w6114` = {"post": "stand:d_wdraw:6114", "tf": "2h", "stop_from": "N1c"}; `w6115` = {"post": "stand:d_wdraw:6115", "tf": "2h", "stop_from": "N1c"}; `w6116` = {"post": "stand:d_wdraw:6116", "tf": "2h", "stop_from": "N1c"}; `w6117` = {"post": "stand:d_wdraw:6117", "tf": "2h", "stop_from": "N1c"}; `w6118` = {"post": "stand:d_wdraw:6118", "tf": "2h", "stop_from": "N1c"}; `w6119` = {"post": "stand:d_wdraw:6119", "tf": "2h", "stop_from": "N1c"}; `w6120` = {"post": "stand:d_wdraw:6120", "tf": "2h", "stop_from": "N1c"}; `w6121` = {"post": "stand:d_wdraw:6121", "tf": "2h", "stop_from": "N1c"}; `w6122` = {"post": "stand:d_wdraw:6122", "tf": "2h", "stop_from": "N1c"}; `w6123` = {"post": "stand:d_wdraw:6123", "tf": "2h", "stop_from": "N1c"}; `w6124` = {"post": "stand:d_wdraw:6124", "tf": "2h", "stop_from": "N1c"}; `w6125` = {"post": "stand:d_wdraw:6125", "tf": "2h", "stop_from": "N1c"}; `w6126` = {"post": "stand:d_wdraw:6126", "tf": "2h", "stop_from": "N1c"}; `w6127` = {"post": "stand:d_wdraw:6127", "tf": "2h", "stop_from": "N1c"}; `w6128` = {"post": "stand:d_wdraw:6128", "tf": "2h", "stop_from": "N1c"}; `w6129` = {"post": "stand:d_wdraw:6129", "tf": "2h", "stop_from": "N1c"}; `w6130` = {"post": "stand:d_wdraw:6130", "tf": "2h", "stop_from": "N1c"}; `w6131` = {"post": "stand:d_wdraw:6131", "tf": "2h", "stop_from": "N1c"}; `w6132` = {"post": "stand:d_wdraw:6132", "tf": "2h", "stop_from": "N1c"}; `w6133` = {"post": "stand:d_wdraw:6133", "tf": "2h", "stop_from": "N1c"}; `w6134` = {"post": "stand:d_wdraw:6134", "tf": "2h", "stop_from": "N1c"}; `w6135` = {"post": "stand:d_wdraw:6135", "tf": "2h", "stop_from": "N1c"}; `w6136` = {"post": "stand:d_wdraw:6136", "tf": "2h", "stop_from": "N1c"}; `w6137` = {"post": "stand:d_wdraw:6137", "tf": "2h", "stop_from": "N1c"}; `w6138` = {"post": "stand:d_wdraw:6138", "tf": "2h", "stop_from": "N1c"}; `w6139` = {"post": "stand:d_wdraw:6139", "tf": "2h", "stop_from": "N1c"}; `w6140` = {"post": "stand:d_wdraw:6140", "tf": "2h", "stop_from": "N1c"}; `w6141` = {"post": "stand:d_wdraw:6141", "tf": "2h", "stop_from": "N1c"}; `w6142` = {"post": "stand:d_wdraw:6142", "tf": "2h", "stop_from": "N1c"}; `w6143` = {"post": "stand:d_wdraw:6143", "tf": "2h", "stop_from": "N1c"}; `w6144` = {"post": "stand:d_wdraw:6144", "tf": "2h", "stop_from": "N1c"}; `w6145` = {"post": "stand:d_wdraw:6145", "tf": "2h", "stop_from": "N1c"}; `w6146` = {"post": "stand:d_wdraw:6146", "tf": "2h", "stop_from": "N1c"}; `w6147` = {"post": "stand:d_wdraw:6147", "tf": "2h", "stop_from": "N1c"}; `w6148` = {"post": "stand:d_wdraw:6148", "tf": "2h", "stop_from": "N1c"}; `w6149` = {"post": "stand:d_wdraw:6149", "tf": "2h", "stop_from": "N1c"}; `w6150` = {"post": "stand:d_wdraw:6150", "tf": "2h", "stop_from": "N1c"}; `w6151` = {"post": "stand:d_wdraw:6151", "tf": "2h", "stop_from": "N1c"}; `w6152` = {"post": "stand:d_wdraw:6152", "tf": "2h", "stop_from": "N1c"}; `w6153` = {"post": "stand:d_wdraw:6153", "tf": "2h", "stop_from": "N1c"}; `w6154` = {"post": "stand:d_wdraw:6154", "tf": "2h", "stop_from": "N1c"}; `w6155` = {"post": "stand:d_wdraw:6155", "tf": "2h", "stop_from": "N1c"}; `w6156` = {"post": "stand:d_wdraw:6156", "tf": "2h", "stop_from": "N1c"}; `w6157` = {"post": "stand:d_wdraw:6157", "tf": "2h", "stop_from": "N1c"}; `w6158` = {"post": "stand:d_wdraw:6158", "tf": "2h", "stop_from": "N1c"}; `w6159` = {"post": "stand:d_wdraw:6159", "tf": "2h", "stop_from": "N1c"}; `w6160` = {"post": "stand:d_wdraw:6160", "tf": "2h", "stop_from": "N1c"}; `w6161` = {"post": "stand:d_wdraw:6161", "tf": "2h", "stop_from": "N1c"}; `w6162` = {"post": "stand:d_wdraw:6162", "tf": "2h", "stop_from": "N1c"}; `w6163` = {"post": "stand:d_wdraw:6163", "tf": "2h", "stop_from": "N1c"}; `w6164` = {"post": "stand:d_wdraw:6164", "tf": "2h", "stop_from": "N1c"}; `w6165` = {"post": "stand:d_wdraw:6165", "tf": "2h", "stop_from": "N1c"}; `w6166` = {"post": "stand:d_wdraw:6166", "tf": "2h", "stop_from": "N1c"}; `w6167` = {"post": "stand:d_wdraw:6167", "tf": "2h", "stop_from": "N1c"}; `w6168` = {"post": "stand:d_wdraw:6168", "tf": "2h", "stop_from": "N1c"}; `w6169` = {"post": "stand:d_wdraw:6169", "tf": "2h", "stop_from": "N1c"}; `w6170` = {"post": "stand:d_wdraw:6170", "tf": "2h", "stop_from": "N1c"}; `w6171` = {"post": "stand:d_wdraw:6171", "tf": "2h", "stop_from": "N1c"}; `w6172` = {"post": "stand:d_wdraw:6172", "tf": "2h", "stop_from": "N1c"}; `w6173` = {"post": "stand:d_wdraw:6173", "tf": "2h", "stop_from": "N1c"}; `w6174` = {"post": "stand:d_wdraw:6174", "tf": "2h", "stop_from": "N1c"}; `w6175` = {"post": "stand:d_wdraw:6175", "tf": "2h", "stop_from": "N1c"}; `w6176` = {"post": "stand:d_wdraw:6176", "tf": "2h", "stop_from": "N1c"}; `w6177` = {"post": "stand:d_wdraw:6177", "tf": "2h", "stop_from": "N1c"}; `w6178` = {"post": "stand:d_wdraw:6178", "tf": "2h", "stop_from": "N1c"}; `w6179` = {"post": "stand:d_wdraw:6179", "tf": "2h", "stop_from": "N1c"}; `w6180` = {"post": "stand:d_wdraw:6180", "tf": "2h", "stop_from": "N1c"}; `w6181` = {"post": "stand:d_wdraw:6181", "tf": "2h", "stop_from": "N1c"}; `w6182` = {"post": "stand:d_wdraw:6182", "tf": "2h", "stop_from": "N1c"}; `w6183` = {"post": "stand:d_wdraw:6183", "tf": "2h", "stop_from": "N1c"}; `w6184` = {"post": "stand:d_wdraw:6184", "tf": "2h", "stop_from": "N1c"}; `w6185` = {"post": "stand:d_wdraw:6185", "tf": "2h", "stop_from": "N1c"}; `w6186` = {"post": "stand:d_wdraw:6186", "tf": "2h", "stop_from": "N1c"}; `w6187` = {"post": "stand:d_wdraw:6187", "tf": "2h", "stop_from": "N1c"}; `w6188` = {"post": "stand:d_wdraw:6188", "tf": "2h", "stop_from": "N1c"}; `w6189` = {"post": "stand:d_wdraw:6189", "tf": "2h", "stop_from": "N1c"}; `w6190` = {"post": "stand:d_wdraw:6190", "tf": "2h", "stop_from": "N1c"}; `w6191` = {"post": "stand:d_wdraw:6191", "tf": "2h", "stop_from": "N1c"}; `w6192` = {"post": "stand:d_wdraw:6192", "tf": "2h", "stop_from": "N1c"}; `w6193` = {"post": "stand:d_wdraw:6193", "tf": "2h", "stop_from": "N1c"}; `w6194` = {"post": "stand:d_wdraw:6194", "tf": "2h", "stop_from": "N1c"}; `w6195` = {"post": "stand:d_wdraw:6195", "tf": "2h", "stop_from": "N1c"}; `w6196` = {"post": "stand:d_wdraw:6196", "tf": "2h", "stop_from": "N1c"}; `w6197` = {"post": "stand:d_wdraw:6197", "tf": "2h", "stop_from": "N1c"}; `w6198` = {"post": "stand:d_wdraw:6198", "tf": "2h", "stop_from": "N1c"}; `w6199` = {"post": "stand:d_wdraw:6199", "tf": "2h", "stop_from": "N1c"}; `w6999` = {"post": "stand:d_wdraw:6999", "tf": "2h", "stop_from": "N1c"}; `w7999` = {"post": "stand:d_wdraw:7999", "tf": "2h", "stop_from": "N1c"}; `w8999` = {"post": "stand:d_wdraw:8999", "tf": "2h", "stop_from": "N1c"}; `w9000` = {"post": "stand:d_wdraw:9000", "tf": "2h", "stop_from": "N1bc"}; `w9001` = {"post": "stand:d_wdraw:9001", "tf": "2h", "stop_from": "N1bc"}; `w9002` = {"post": "stand:d_wdraw:9002", "tf": "2h", "stop_from": "N1bc"}; `w9003` = {"post": "stand:d_wdraw:9003", "tf": "2h", "stop_from": "N1bc"}; `w9004` = {"post": "stand:d_wdraw:9004", "tf": "2h", "stop_from": "N1bc"}; `w9005` = {"post": "stand:d_wdraw:9005", "tf": "2h", "stop_from": "N1bc"}; `w9006` = {"post": "stand:d_wdraw:9006", "tf": "2h", "stop_from": "N1bc"}; `w9007` = {"post": "stand:d_wdraw:9007", "tf": "2h", "stop_from": "N1bc"}; `w9008` = {"post": "stand:d_wdraw:9008", "tf": "2h", "stop_from": "N1bc"}; `w9009` = {"post": "stand:d_wdraw:9009", "tf": "2h", "stop_from": "N1bc"}; `w9010` = {"post": "stand:d_wdraw:9010", "tf": "2h", "stop_from": "N1bc"}; `w9011` = {"post": "stand:d_wdraw:9011", "tf": "2h", "stop_from": "N1bc"}; `w9012` = {"post": "stand:d_wdraw:9012", "tf": "2h", "stop_from": "N1bc"}; `w9013` = {"post": "stand:d_wdraw:9013", "tf": "2h", "stop_from": "N1bc"}; `w9014` = {"post": "stand:d_wdraw:9014", "tf": "2h", "stop_from": "N1bc"}; `w9015` = {"post": "stand:d_wdraw:9015", "tf": "2h", "stop_from": "N1bc"}; `w9016` = {"post": "stand:d_wdraw:9016", "tf": "2h", "stop_from": "N1bc"}; `w9017` = {"post": "stand:d_wdraw:9017", "tf": "2h", "stop_from": "N1bc"}; `w9018` = {"post": "stand:d_wdraw:9018", "tf": "2h", "stop_from": "N1bc"}; `w9019` = {"post": "stand:d_wdraw:9019", "tf": "2h", "stop_from": "N1bc"}; `w9020` = {"post": "stand:d_wdraw:9020", "tf": "2h", "stop_from": "N1bc"}; `w9021` = {"post": "stand:d_wdraw:9021", "tf": "2h", "stop_from": "N1bc"}; `w9022` = {"post": "stand:d_wdraw:9022", "tf": "2h", "stop_from": "N1bc"}; `w9023` = {"post": "stand:d_wdraw:9023", "tf": "2h", "stop_from": "N1bc"}; `w9024` = {"post": "stand:d_wdraw:9024", "tf": "2h", "stop_from": "N1bc"}; `w9025` = {"post": "stand:d_wdraw:9025", "tf": "2h", "stop_from": "N1bc"}; `w9026` = {"post": "stand:d_wdraw:9026", "tf": "2h", "stop_from": "N1bc"}; `w9027` = {"post": "stand:d_wdraw:9027", "tf": "2h", "stop_from": "N1bc"}; `w9028` = {"post": "stand:d_wdraw:9028", "tf": "2h", "stop_from": "N1bc"}; `w9029` = {"post": "stand:d_wdraw:9029", "tf": "2h", "stop_from": "N1bc"}; `w9030` = {"post": "stand:d_wdraw:9030", "tf": "2h", "stop_from": "N1bc"}; `w9031` = {"post": "stand:d_wdraw:9031", "tf": "2h", "stop_from": "N1bc"}; `w9032` = {"post": "stand:d_wdraw:9032", "tf": "2h", "stop_from": "N1bc"}; `w9033` = {"post": "stand:d_wdraw:9033", "tf": "2h", "stop_from": "N1bc"}; `w9034` = {"post": "stand:d_wdraw:9034", "tf": "2h", "stop_from": "N1bc"}; `w9035` = {"post": "stand:d_wdraw:9035", "tf": "2h", "stop_from": "N1bc"}; `w9036` = {"post": "stand:d_wdraw:9036", "tf": "2h", "stop_from": "N1bc"}; `w9037` = {"post": "stand:d_wdraw:9037", "tf": "2h", "stop_from": "N1bc"}; `w9038` = {"post": "stand:d_wdraw:9038", "tf": "2h", "stop_from": "N1bc"}; `w9039` = {"post": "stand:d_wdraw:9039", "tf": "2h", "stop_from": "N1bc"}; `w9040` = {"post": "stand:d_wdraw:9040", "tf": "2h", "stop_from": "N1bc"}; `w9041` = {"post": "stand:d_wdraw:9041", "tf": "2h", "stop_from": "N1bc"}; `w9042` = {"post": "stand:d_wdraw:9042", "tf": "2h", "stop_from": "N1bc"}; `w9043` = {"post": "stand:d_wdraw:9043", "tf": "2h", "stop_from": "N1bc"}; `w9044` = {"post": "stand:d_wdraw:9044", "tf": "2h", "stop_from": "N1bc"}; `w9045` = {"post": "stand:d_wdraw:9045", "tf": "2h", "stop_from": "N1bc"}; `w9046` = {"post": "stand:d_wdraw:9046", "tf": "2h", "stop_from": "N1bc"}; `w9047` = {"post": "stand:d_wdraw:9047", "tf": "2h", "stop_from": "N1bc"}; `w9048` = {"post": "stand:d_wdraw:9048", "tf": "2h", "stop_from": "N1bc"}; `w9049` = {"post": "stand:d_wdraw:9049", "tf": "2h", "stop_from": "N1bc"}; `w9050` = {"post": "stand:d_wdraw:9050", "tf": "2h", "stop_from": "N1bc"}; `w9051` = {"post": "stand:d_wdraw:9051", "tf": "2h", "stop_from": "N1bc"}; `w9052` = {"post": "stand:d_wdraw:9052", "tf": "2h", "stop_from": "N1bc"}; `w9053` = {"post": "stand:d_wdraw:9053", "tf": "2h", "stop_from": "N1bc"}; `w9054` = {"post": "stand:d_wdraw:9054", "tf": "2h", "stop_from": "N1bc"}; `w9055` = {"post": "stand:d_wdraw:9055", "tf": "2h", "stop_from": "N1bc"}; `w9056` = {"post": "stand:d_wdraw:9056", "tf": "2h", "stop_from": "N1bc"}; `w9057` = {"post": "stand:d_wdraw:9057", "tf": "2h", "stop_from": "N1bc"}; `w9058` = {"post": "stand:d_wdraw:9058", "tf": "2h", "stop_from": "N1bc"}; `w9059` = {"post": "stand:d_wdraw:9059", "tf": "2h", "stop_from": "N1bc"}; `w9060` = {"post": "stand:d_wdraw:9060", "tf": "2h", "stop_from": "N1bc"}; `w9061` = {"post": "stand:d_wdraw:9061", "tf": "2h", "stop_from": "N1bc"}; `w9062` = {"post": "stand:d_wdraw:9062", "tf": "2h", "stop_from": "N1bc"}; `w9063` = {"post": "stand:d_wdraw:9063", "tf": "2h", "stop_from": "N1bc"}; `w9064` = {"post": "stand:d_wdraw:9064", "tf": "2h", "stop_from": "N1bc"}; `w9065` = {"post": "stand:d_wdraw:9065", "tf": "2h", "stop_from": "N1bc"}; `w9066` = {"post": "stand:d_wdraw:9066", "tf": "2h", "stop_from": "N1bc"}; `w9067` = {"post": "stand:d_wdraw:9067", "tf": "2h", "stop_from": "N1bc"}; `w9068` = {"post": "stand:d_wdraw:9068", "tf": "2h", "stop_from": "N1bc"}; `w9069` = {"post": "stand:d_wdraw:9069", "tf": "2h", "stop_from": "N1bc"}; `w9070` = {"post": "stand:d_wdraw:9070", "tf": "2h", "stop_from": "N1bc"}; `w9071` = {"post": "stand:d_wdraw:9071", "tf": "2h", "stop_from": "N1bc"}; `w9072` = {"post": "stand:d_wdraw:9072", "tf": "2h", "stop_from": "N1bc"}; `w9073` = {"post": "stand:d_wdraw:9073", "tf": "2h", "stop_from": "N1bc"}; `w9074` = {"post": "stand:d_wdraw:9074", "tf": "2h", "stop_from": "N1bc"}; `w9075` = {"post": "stand:d_wdraw:9075", "tf": "2h", "stop_from": "N1bc"}; `w9076` = {"post": "stand:d_wdraw:9076", "tf": "2h", "stop_from": "N1bc"}; `w9077` = {"post": "stand:d_wdraw:9077", "tf": "2h", "stop_from": "N1bc"}; `w9078` = {"post": "stand:d_wdraw:9078", "tf": "2h", "stop_from": "N1bc"}; `w9079` = {"post": "stand:d_wdraw:9079", "tf": "2h", "stop_from": "N1bc"}; `w9080` = {"post": "stand:d_wdraw:9080", "tf": "2h", "stop_from": "N1bc"}; `w9081` = {"post": "stand:d_wdraw:9081", "tf": "2h", "stop_from": "N1bc"}; `w9082` = {"post": "stand:d_wdraw:9082", "tf": "2h", "stop_from": "N1bc"}; `w9083` = {"post": "stand:d_wdraw:9083", "tf": "2h", "stop_from": "N1bc"}; `w9084` = {"post": "stand:d_wdraw:9084", "tf": "2h", "stop_from": "N1bc"}; `w9085` = {"post": "stand:d_wdraw:9085", "tf": "2h", "stop_from": "N1bc"}; `w9086` = {"post": "stand:d_wdraw:9086", "tf": "2h", "stop_from": "N1bc"}; `w9087` = {"post": "stand:d_wdraw:9087", "tf": "2h", "stop_from": "N1bc"}; `w9088` = {"post": "stand:d_wdraw:9088", "tf": "2h", "stop_from": "N1bc"}; `w9089` = {"post": "stand:d_wdraw:9089", "tf": "2h", "stop_from": "N1bc"}; `w9090` = {"post": "stand:d_wdraw:9090", "tf": "2h", "stop_from": "N1bc"}; `w9091` = {"post": "stand:d_wdraw:9091", "tf": "2h", "stop_from": "N1bc"}; `w9092` = {"post": "stand:d_wdraw:9092", "tf": "2h", "stop_from": "N1bc"}; `w9093` = {"post": "stand:d_wdraw:9093", "tf": "2h", "stop_from": "N1bc"}; `w9094` = {"post": "stand:d_wdraw:9094", "tf": "2h", "stop_from": "N1bc"}; `w9095` = {"post": "stand:d_wdraw:9095", "tf": "2h", "stop_from": "N1bc"}; `w9096` = {"post": "stand:d_wdraw:9096", "tf": "2h", "stop_from": "N1bc"}; `w9097` = {"post": "stand:d_wdraw:9097", "tf": "2h", "stop_from": "N1bc"}; `w9098` = {"post": "stand:d_wdraw:9098", "tf": "2h", "stop_from": "N1bc"}; `w9099` = {"post": "stand:d_wdraw:9099", "tf": "2h", "stop_from": "N1bc"}; `w9100` = {"post": "stand:d_wdraw:9100", "tf": "2h", "stop_from": "N1bc"}; `w9101` = {"post": "stand:d_wdraw:9101", "tf": "2h", "stop_from": "N1bc"}; `w9102` = {"post": "stand:d_wdraw:9102", "tf": "2h", "stop_from": "N1bc"}; `w9103` = {"post": "stand:d_wdraw:9103", "tf": "2h", "stop_from": "N1bc"}; `w9104` = {"post": "stand:d_wdraw:9104", "tf": "2h", "stop_from": "N1bc"}; `w9105` = {"post": "stand:d_wdraw:9105", "tf": "2h", "stop_from": "N1bc"}; `w9106` = {"post": "stand:d_wdraw:9106", "tf": "2h", "stop_from": "N1bc"}; `w9107` = {"post": "stand:d_wdraw:9107", "tf": "2h", "stop_from": "N1bc"}; `w9108` = {"post": "stand:d_wdraw:9108", "tf": "2h", "stop_from": "N1bc"}; `w9109` = {"post": "stand:d_wdraw:9109", "tf": "2h", "stop_from": "N1bc"}; `w9110` = {"post": "stand:d_wdraw:9110", "tf": "2h", "stop_from": "N1bc"}; `w9111` = {"post": "stand:d_wdraw:9111", "tf": "2h", "stop_from": "N1bc"}; `w9112` = {"post": "stand:d_wdraw:9112", "tf": "2h", "stop_from": "N1bc"}; `w9113` = {"post": "stand:d_wdraw:9113", "tf": "2h", "stop_from": "N1bc"}; `w9114` = {"post": "stand:d_wdraw:9114", "tf": "2h", "stop_from": "N1bc"}; `w9115` = {"post": "stand:d_wdraw:9115", "tf": "2h", "stop_from": "N1bc"}; `w9116` = {"post": "stand:d_wdraw:9116", "tf": "2h", "stop_from": "N1bc"}; `w9117` = {"post": "stand:d_wdraw:9117", "tf": "2h", "stop_from": "N1bc"}; `w9118` = {"post": "stand:d_wdraw:9118", "tf": "2h", "stop_from": "N1bc"}; `w9119` = {"post": "stand:d_wdraw:9119", "tf": "2h", "stop_from": "N1bc"}; `w9120` = {"post": "stand:d_wdraw:9120", "tf": "2h", "stop_from": "N1bc"}; `w9121` = {"post": "stand:d_wdraw:9121", "tf": "2h", "stop_from": "N1bc"}; `w9122` = {"post": "stand:d_wdraw:9122", "tf": "2h", "stop_from": "N1bc"}; `w9123` = {"post": "stand:d_wdraw:9123", "tf": "2h", "stop_from": "N1bc"}; `w9124` = {"post": "stand:d_wdraw:9124", "tf": "2h", "stop_from": "N1bc"}; `w9125` = {"post": "stand:d_wdraw:9125", "tf": "2h", "stop_from": "N1bc"}; `w9126` = {"post": "stand:d_wdraw:9126", "tf": "2h", "stop_from": "N1bc"}; `w9127` = {"post": "stand:d_wdraw:9127", "tf": "2h", "stop_from": "N1bc"}; `w9128` = {"post": "stand:d_wdraw:9128", "tf": "2h", "stop_from": "N1bc"}; `w9129` = {"post": "stand:d_wdraw:9129", "tf": "2h", "stop_from": "N1bc"}; `w9130` = {"post": "stand:d_wdraw:9130", "tf": "2h", "stop_from": "N1bc"}; `w9131` = {"post": "stand:d_wdraw:9131", "tf": "2h", "stop_from": "N1bc"}; `w9132` = {"post": "stand:d_wdraw:9132", "tf": "2h", "stop_from": "N1bc"}; `w9133` = {"post": "stand:d_wdraw:9133", "tf": "2h", "stop_from": "N1bc"}; `w9134` = {"post": "stand:d_wdraw:9134", "tf": "2h", "stop_from": "N1bc"}; `w9135` = {"post": "stand:d_wdraw:9135", "tf": "2h", "stop_from": "N1bc"}; `w9136` = {"post": "stand:d_wdraw:9136", "tf": "2h", "stop_from": "N1bc"}; `w9137` = {"post": "stand:d_wdraw:9137", "tf": "2h", "stop_from": "N1bc"}; `w9138` = {"post": "stand:d_wdraw:9138", "tf": "2h", "stop_from": "N1bc"}; `w9139` = {"post": "stand:d_wdraw:9139", "tf": "2h", "stop_from": "N1bc"}; `w9140` = {"post": "stand:d_wdraw:9140", "tf": "2h", "stop_from": "N1bc"}; `w9141` = {"post": "stand:d_wdraw:9141", "tf": "2h", "stop_from": "N1bc"}; `w9142` = {"post": "stand:d_wdraw:9142", "tf": "2h", "stop_from": "N1bc"}; `w9143` = {"post": "stand:d_wdraw:9143", "tf": "2h", "stop_from": "N1bc"}; `w9144` = {"post": "stand:d_wdraw:9144", "tf": "2h", "stop_from": "N1bc"}; `w9145` = {"post": "stand:d_wdraw:9145", "tf": "2h", "stop_from": "N1bc"}; `w9146` = {"post": "stand:d_wdraw:9146", "tf": "2h", "stop_from": "N1bc"}; `w9147` = {"post": "stand:d_wdraw:9147", "tf": "2h", "stop_from": "N1bc"}; `w9148` = {"post": "stand:d_wdraw:9148", "tf": "2h", "stop_from": "N1bc"}; `w9149` = {"post": "stand:d_wdraw:9149", "tf": "2h", "stop_from": "N1bc"}; `w9150` = {"post": "stand:d_wdraw:9150", "tf": "2h", "stop_from": "N1bc"}; `w9151` = {"post": "stand:d_wdraw:9151", "tf": "2h", "stop_from": "N1bc"}; `w9152` = {"post": "stand:d_wdraw:9152", "tf": "2h", "stop_from": "N1bc"}; `w9153` = {"post": "stand:d_wdraw:9153", "tf": "2h", "stop_from": "N1bc"}; `w9154` = {"post": "stand:d_wdraw:9154", "tf": "2h", "stop_from": "N1bc"}; `w9155` = {"post": "stand:d_wdraw:9155", "tf": "2h", "stop_from": "N1bc"}; `w9156` = {"post": "stand:d_wdraw:9156", "tf": "2h", "stop_from": "N1bc"}; `w9157` = {"post": "stand:d_wdraw:9157", "tf": "2h", "stop_from": "N1bc"}; `w9158` = {"post": "stand:d_wdraw:9158", "tf": "2h", "stop_from": "N1bc"}; `w9159` = {"post": "stand:d_wdraw:9159", "tf": "2h", "stop_from": "N1bc"}; `w9160` = {"post": "stand:d_wdraw:9160", "tf": "2h", "stop_from": "N1bc"}; `w9161` = {"post": "stand:d_wdraw:9161", "tf": "2h", "stop_from": "N1bc"}; `w9162` = {"post": "stand:d_wdraw:9162", "tf": "2h", "stop_from": "N1bc"}; `w9163` = {"post": "stand:d_wdraw:9163", "tf": "2h", "stop_from": "N1bc"}; `w9164` = {"post": "stand:d_wdraw:9164", "tf": "2h", "stop_from": "N1bc"}; `w9165` = {"post": "stand:d_wdraw:9165", "tf": "2h", "stop_from": "N1bc"}; `w9166` = {"post": "stand:d_wdraw:9166", "tf": "2h", "stop_from": "N1bc"}; `w9167` = {"post": "stand:d_wdraw:9167", "tf": "2h", "stop_from": "N1bc"}; `w9168` = {"post": "stand:d_wdraw:9168", "tf": "2h", "stop_from": "N1bc"}; `w9169` = {"post": "stand:d_wdraw:9169", "tf": "2h", "stop_from": "N1bc"}; `w9170` = {"post": "stand:d_wdraw:9170", "tf": "2h", "stop_from": "N1bc"}; `w9171` = {"post": "stand:d_wdraw:9171", "tf": "2h", "stop_from": "N1bc"}; `w9172` = {"post": "stand:d_wdraw:9172", "tf": "2h", "stop_from": "N1bc"}; `w9173` = {"post": "stand:d_wdraw:9173", "tf": "2h", "stop_from": "N1bc"}; `w9174` = {"post": "stand:d_wdraw:9174", "tf": "2h", "stop_from": "N1bc"}; `w9175` = {"post": "stand:d_wdraw:9175", "tf": "2h", "stop_from": "N1bc"}; `w9176` = {"post": "stand:d_wdraw:9176", "tf": "2h", "stop_from": "N1bc"}; `w9177` = {"post": "stand:d_wdraw:9177", "tf": "2h", "stop_from": "N1bc"}; `w9178` = {"post": "stand:d_wdraw:9178", "tf": "2h", "stop_from": "N1bc"}; `w9179` = {"post": "stand:d_wdraw:9179", "tf": "2h", "stop_from": "N1bc"}; `w9180` = {"post": "stand:d_wdraw:9180", "tf": "2h", "stop_from": "N1bc"}; `w9181` = {"post": "stand:d_wdraw:9181", "tf": "2h", "stop_from": "N1bc"}; `w9182` = {"post": "stand:d_wdraw:9182", "tf": "2h", "stop_from": "N1bc"}; `w9183` = {"post": "stand:d_wdraw:9183", "tf": "2h", "stop_from": "N1bc"}; `w9184` = {"post": "stand:d_wdraw:9184", "tf": "2h", "stop_from": "N1bc"}; `w9185` = {"post": "stand:d_wdraw:9185", "tf": "2h", "stop_from": "N1bc"}; `w9186` = {"post": "stand:d_wdraw:9186", "tf": "2h", "stop_from": "N1bc"}; `w9187` = {"post": "stand:d_wdraw:9187", "tf": "2h", "stop_from": "N1bc"}; `w9188` = {"post": "stand:d_wdraw:9188", "tf": "2h", "stop_from": "N1bc"}; `w9189` = {"post": "stand:d_wdraw:9189", "tf": "2h", "stop_from": "N1bc"}; `w9190` = {"post": "stand:d_wdraw:9190", "tf": "2h", "stop_from": "N1bc"}; `w9191` = {"post": "stand:d_wdraw:9191", "tf": "2h", "stop_from": "N1bc"}; `w9192` = {"post": "stand:d_wdraw:9192", "tf": "2h", "stop_from": "N1bc"}; `w9193` = {"post": "stand:d_wdraw:9193", "tf": "2h", "stop_from": "N1bc"}; `w9194` = {"post": "stand:d_wdraw:9194", "tf": "2h", "stop_from": "N1bc"}; `w9195` = {"post": "stand:d_wdraw:9195", "tf": "2h", "stop_from": "N1bc"}; `w9196` = {"post": "stand:d_wdraw:9196", "tf": "2h", "stop_from": "N1bc"}; `w9197` = {"post": "stand:d_wdraw:9197", "tf": "2h", "stop_from": "N1bc"}; `w9198` = {"post": "stand:d_wdraw:9198", "tf": "2h", "stop_from": "N1bc"}; `w9199` = {"post": "stand:d_wdraw:9199", "tf": "2h", "stop_from": "N1bc"}; `w9999` = {"post": "stand:d_wdraw:9999", "tf": "2h", "stop_from": "N1bc"}

Регрессии:

- K1c: 2h узел nodes_d_0a[0]: кандидатов 1288, R1 REG_OK, LEG max |Σ ног − P&L| 0.00e+00 (LEG_OK), пауза: заблокировано 0; 18 с
- N1c: 2h узел nodes_d_0a[1]: кандидатов 716, R1 REG_OK, LEG max |Σ ног − P&L| 0.00e+00 (LEG_OK), пауза: заблокировано 0; 18 с
- N1bc: 2h узел nodes_d_4a[0]: кандидатов 716, R1 REG_FAIL, LEG max |Σ ног − P&L| 0.00e+00 (LEG_OK), пауза: заблокировано 0; 36 с
- op_K1: готовые сделки stand:d_0a:0 (1153); стоп / ранг из K1c — найдены у 100.0 % сделок (нет — плечо 3)
- op_N1: готовые сделки stand:d_0a:1 (632); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- op_N1b: готовые сделки stand:d_4as:0 (678); стоп / ранг из N1bc — найдены у 92.3 % сделок (нет — плечо 3)
- w999: готовые сделки stand:d_wdraw:999 (875); стоп / ранг из K1c — найдены у 100.0 % сделок (нет — плечо 3)
- w1999: готовые сделки stand:d_wdraw:1999 (724); стоп / ранг из K1c — найдены у 100.0 % сделок (нет — плечо 3)
- w2999: готовые сделки stand:d_wdraw:2999 (588); стоп / ранг из K1c — найдены у 100.0 % сделок (нет — плечо 3)
- w3999: готовые сделки stand:d_wdraw:3999 (399); стоп / ранг из K1c — найдены у 100.0 % сделок (нет — плечо 3)
- w4999: готовые сделки stand:d_wdraw:4999 (255); стоп / ранг из K1c — найдены у 100.0 % сделок (нет — плечо 3)
- w5999: готовые сделки stand:d_wdraw:5999 (466); стоп / ранг из N1c — найдены у 99.1 % сделок (нет — плечо 3)
- w6000: готовые сделки stand:d_wdraw:6000 (231); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6001: готовые сделки stand:d_wdraw:6001 (230); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6002: готовые сделки stand:d_wdraw:6002 (224); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6003: готовые сделки stand:d_wdraw:6003 (229); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6004: готовые сделки stand:d_wdraw:6004 (220); стоп / ранг из N1c — найдены у 99.5 % сделок (нет — плечо 3)
- w6005: готовые сделки stand:d_wdraw:6005 (226); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6006: готовые сделки stand:d_wdraw:6006 (232); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6007: готовые сделки stand:d_wdraw:6007 (221); стоп / ранг из N1c — найдены у 99.5 % сделок (нет — плечо 3)
- w6008: готовые сделки stand:d_wdraw:6008 (225); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6009: готовые сделки stand:d_wdraw:6009 (224); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6010: готовые сделки stand:d_wdraw:6010 (230); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6011: готовые сделки stand:d_wdraw:6011 (233); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6012: готовые сделки stand:d_wdraw:6012 (229); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6013: готовые сделки stand:d_wdraw:6013 (226); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6014: готовые сделки stand:d_wdraw:6014 (229); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6015: готовые сделки stand:d_wdraw:6015 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6016: готовые сделки stand:d_wdraw:6016 (223); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6017: готовые сделки stand:d_wdraw:6017 (231); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6018: готовые сделки stand:d_wdraw:6018 (232); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6019: готовые сделки stand:d_wdraw:6019 (216); стоп / ранг из N1c — найдены у 99.5 % сделок (нет — плечо 3)
- w6020: готовые сделки stand:d_wdraw:6020 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6021: готовые сделки stand:d_wdraw:6021 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6022: готовые сделки stand:d_wdraw:6022 (239); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6023: готовые сделки stand:d_wdraw:6023 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6024: готовые сделки stand:d_wdraw:6024 (229); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6025: готовые сделки stand:d_wdraw:6025 (224); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6026: готовые сделки stand:d_wdraw:6026 (240); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6027: готовые сделки stand:d_wdraw:6027 (229); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6028: готовые сделки stand:d_wdraw:6028 (234); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6029: готовые сделки stand:d_wdraw:6029 (217); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6030: готовые сделки stand:d_wdraw:6030 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6031: готовые сделки stand:d_wdraw:6031 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6032: готовые сделки stand:d_wdraw:6032 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6033: готовые сделки stand:d_wdraw:6033 (232); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6034: готовые сделки stand:d_wdraw:6034 (217); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6035: готовые сделки stand:d_wdraw:6035 (235); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6036: готовые сделки stand:d_wdraw:6036 (224); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6037: готовые сделки stand:d_wdraw:6037 (223); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6038: готовые сделки stand:d_wdraw:6038 (232); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6039: готовые сделки stand:d_wdraw:6039 (226); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6040: готовые сделки stand:d_wdraw:6040 (242); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6041: готовые сделки stand:d_wdraw:6041 (235); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6042: готовые сделки stand:d_wdraw:6042 (223); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6043: готовые сделки stand:d_wdraw:6043 (226); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6044: готовые сделки stand:d_wdraw:6044 (229); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6045: готовые сделки stand:d_wdraw:6045 (234); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6046: готовые сделки stand:d_wdraw:6046 (225); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6047: готовые сделки stand:d_wdraw:6047 (228); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6048: готовые сделки stand:d_wdraw:6048 (226); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6049: готовые сделки stand:d_wdraw:6049 (230); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6050: готовые сделки stand:d_wdraw:6050 (231); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6051: готовые сделки stand:d_wdraw:6051 (220); стоп / ранг из N1c — найдены у 99.5 % сделок (нет — плечо 3)
- w6052: готовые сделки stand:d_wdraw:6052 (237); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6053: готовые сделки stand:d_wdraw:6053 (230); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6054: готовые сделки stand:d_wdraw:6054 (242); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6055: готовые сделки stand:d_wdraw:6055 (231); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6056: готовые сделки stand:d_wdraw:6056 (239); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6057: готовые сделки stand:d_wdraw:6057 (245); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6058: готовые сделки stand:d_wdraw:6058 (223); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6059: готовые сделки stand:d_wdraw:6059 (223); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6060: готовые сделки stand:d_wdraw:6060 (237); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6061: готовые сделки stand:d_wdraw:6061 (232); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6062: готовые сделки stand:d_wdraw:6062 (231); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6063: готовые сделки stand:d_wdraw:6063 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6064: готовые сделки stand:d_wdraw:6064 (235); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6065: готовые сделки stand:d_wdraw:6065 (232); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6066: готовые сделки stand:d_wdraw:6066 (220); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6067: готовые сделки stand:d_wdraw:6067 (230); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6068: готовые сделки stand:d_wdraw:6068 (223); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6069: готовые сделки stand:d_wdraw:6069 (238); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6070: готовые сделки stand:d_wdraw:6070 (232); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6071: готовые сделки stand:d_wdraw:6071 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6072: готовые сделки stand:d_wdraw:6072 (215); стоп / ранг из N1c — найдены у 99.5 % сделок (нет — плечо 3)
- w6073: готовые сделки stand:d_wdraw:6073 (228); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6074: готовые сделки stand:d_wdraw:6074 (225); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6075: готовые сделки stand:d_wdraw:6075 (228); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6076: готовые сделки stand:d_wdraw:6076 (223); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6077: готовые сделки stand:d_wdraw:6077 (233); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6078: готовые сделки stand:d_wdraw:6078 (223); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6079: готовые сделки stand:d_wdraw:6079 (226); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6080: готовые сделки stand:d_wdraw:6080 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6081: готовые сделки stand:d_wdraw:6081 (231); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6082: готовые сделки stand:d_wdraw:6082 (236); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6083: готовые сделки stand:d_wdraw:6083 (240); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6084: готовые сделки stand:d_wdraw:6084 (231); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6085: готовые сделки stand:d_wdraw:6085 (235); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6086: готовые сделки stand:d_wdraw:6086 (236); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6087: готовые сделки stand:d_wdraw:6087 (232); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6088: готовые сделки stand:d_wdraw:6088 (230); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6089: готовые сделки stand:d_wdraw:6089 (226); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6090: готовые сделки stand:d_wdraw:6090 (234); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6091: готовые сделки stand:d_wdraw:6091 (239); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6092: готовые сделки stand:d_wdraw:6092 (232); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6093: готовые сделки stand:d_wdraw:6093 (229); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6094: готовые сделки stand:d_wdraw:6094 (217); стоп / ранг из N1c — найдены у 99.5 % сделок (нет — плечо 3)
- w6095: готовые сделки stand:d_wdraw:6095 (241); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6096: готовые сделки stand:d_wdraw:6096 (232); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6097: готовые сделки stand:d_wdraw:6097 (240); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6098: готовые сделки stand:d_wdraw:6098 (217); стоп / ранг из N1c — найдены у 99.5 % сделок (нет — плечо 3)
- w6099: готовые сделки stand:d_wdraw:6099 (226); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6100: готовые сделки stand:d_wdraw:6100 (229); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6101: готовые сделки stand:d_wdraw:6101 (236); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6102: готовые сделки stand:d_wdraw:6102 (235); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6103: готовые сделки stand:d_wdraw:6103 (226); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6104: готовые сделки stand:d_wdraw:6104 (224); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6105: готовые сделки stand:d_wdraw:6105 (233); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6106: готовые сделки stand:d_wdraw:6106 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6107: готовые сделки stand:d_wdraw:6107 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6108: готовые сделки stand:d_wdraw:6108 (233); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6109: готовые сделки stand:d_wdraw:6109 (242); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6110: готовые сделки stand:d_wdraw:6110 (239); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6111: готовые сделки stand:d_wdraw:6111 (233); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6112: готовые сделки stand:d_wdraw:6112 (231); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6113: готовые сделки stand:d_wdraw:6113 (218); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6114: готовые сделки stand:d_wdraw:6114 (227); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6115: готовые сделки stand:d_wdraw:6115 (236); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6116: готовые сделки stand:d_wdraw:6116 (223); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6117: готовые сделки stand:d_wdraw:6117 (228); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6118: готовые сделки stand:d_wdraw:6118 (224); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6119: готовые сделки stand:d_wdraw:6119 (236); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6120: готовые сделки stand:d_wdraw:6120 (227); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6121: готовые сделки stand:d_wdraw:6121 (229); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6122: готовые сделки stand:d_wdraw:6122 (224); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6123: готовые сделки stand:d_wdraw:6123 (234); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6124: готовые сделки stand:d_wdraw:6124 (232); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6125: готовые сделки stand:d_wdraw:6125 (236); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6126: готовые сделки stand:d_wdraw:6126 (235); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6127: готовые сделки stand:d_wdraw:6127 (231); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6128: готовые сделки stand:d_wdraw:6128 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6129: готовые сделки stand:d_wdraw:6129 (225); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6130: готовые сделки stand:d_wdraw:6130 (219); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6131: готовые сделки stand:d_wdraw:6131 (238); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6132: готовые сделки stand:d_wdraw:6132 (230); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6133: готовые сделки stand:d_wdraw:6133 (235); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6134: готовые сделки stand:d_wdraw:6134 (234); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6135: готовые сделки stand:d_wdraw:6135 (222); стоп / ранг из N1c — найдены у 99.5 % сделок (нет — плечо 3)
- w6136: готовые сделки stand:d_wdraw:6136 (232); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6137: готовые сделки stand:d_wdraw:6137 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6138: готовые сделки stand:d_wdraw:6138 (228); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6139: готовые сделки stand:d_wdraw:6139 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6140: готовые сделки stand:d_wdraw:6140 (221); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6141: готовые сделки stand:d_wdraw:6141 (227); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6142: готовые сделки stand:d_wdraw:6142 (236); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6143: готовые сделки stand:d_wdraw:6143 (230); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6144: готовые сделки stand:d_wdraw:6144 (225); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6145: готовые сделки stand:d_wdraw:6145 (234); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6146: готовые сделки stand:d_wdraw:6146 (232); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6147: готовые сделки stand:d_wdraw:6147 (224); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6148: готовые сделки stand:d_wdraw:6148 (231); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6149: готовые сделки stand:d_wdraw:6149 (236); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6150: готовые сделки stand:d_wdraw:6150 (231); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6151: готовые сделки stand:d_wdraw:6151 (216); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6152: готовые сделки stand:d_wdraw:6152 (231); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6153: готовые сделки stand:d_wdraw:6153 (234); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6154: готовые сделки stand:d_wdraw:6154 (223); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6155: готовые сделки stand:d_wdraw:6155 (229); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6156: готовые сделки stand:d_wdraw:6156 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6157: готовые сделки stand:d_wdraw:6157 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6158: готовые сделки stand:d_wdraw:6158 (231); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6159: готовые сделки stand:d_wdraw:6159 (223); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6160: готовые сделки stand:d_wdraw:6160 (245); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6161: готовые сделки stand:d_wdraw:6161 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6162: готовые сделки stand:d_wdraw:6162 (228); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6163: готовые сделки stand:d_wdraw:6163 (228); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6164: готовые сделки stand:d_wdraw:6164 (219); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6165: готовые сделки stand:d_wdraw:6165 (234); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6166: готовые сделки stand:d_wdraw:6166 (229); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6167: готовые сделки stand:d_wdraw:6167 (240); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6168: готовые сделки stand:d_wdraw:6168 (238); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6169: готовые сделки stand:d_wdraw:6169 (231); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6170: готовые сделки stand:d_wdraw:6170 (234); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6171: готовые сделки stand:d_wdraw:6171 (229); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6172: готовые сделки stand:d_wdraw:6172 (224); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6173: готовые сделки stand:d_wdraw:6173 (226); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6174: готовые сделки stand:d_wdraw:6174 (212); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6175: готовые сделки stand:d_wdraw:6175 (235); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6176: готовые сделки stand:d_wdraw:6176 (236); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6177: готовые сделки stand:d_wdraw:6177 (233); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6178: готовые сделки stand:d_wdraw:6178 (234); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6179: готовые сделки stand:d_wdraw:6179 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6180: готовые сделки stand:d_wdraw:6180 (221); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6181: готовые сделки stand:d_wdraw:6181 (237); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6182: готовые сделки stand:d_wdraw:6182 (232); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6183: готовые сделки stand:d_wdraw:6183 (236); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6184: готовые сделки stand:d_wdraw:6184 (232); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6185: готовые сделки stand:d_wdraw:6185 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6186: готовые сделки stand:d_wdraw:6186 (232); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6187: готовые сделки stand:d_wdraw:6187 (224); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6188: готовые сделки stand:d_wdraw:6188 (235); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6189: готовые сделки stand:d_wdraw:6189 (225); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6190: готовые сделки stand:d_wdraw:6190 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6191: готовые сделки stand:d_wdraw:6191 (213); стоп / ранг из N1c — найдены у 99.5 % сделок (нет — плечо 3)
- w6192: готовые сделки stand:d_wdraw:6192 (237); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6193: готовые сделки stand:d_wdraw:6193 (220); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6194: готовые сделки stand:d_wdraw:6194 (221); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6195: готовые сделки stand:d_wdraw:6195 (222); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6196: готовые сделки stand:d_wdraw:6196 (238); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6197: готовые сделки stand:d_wdraw:6197 (218); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6198: готовые сделки stand:d_wdraw:6198 (227); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w6199: готовые сделки stand:d_wdraw:6199 (235); стоп / ранг из N1c — найдены у 99.6 % сделок (нет — плечо 3)
- w6999: готовые сделки stand:d_wdraw:6999 (297); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w7999: готовые сделки stand:d_wdraw:7999 (192); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w8999: готовые сделки stand:d_wdraw:8999 (121); стоп / ранг из N1c — найдены у 100.0 % сделок (нет — плечо 3)
- w9000: готовые сделки stand:d_wdraw:9000 (248); стоп / ранг из N1bc — найдены у 91.9 % сделок (нет — плечо 3)
- w9001: готовые сделки stand:d_wdraw:9001 (245); стоп / ранг из N1bc — найдены у 93.1 % сделок (нет — плечо 3)
- w9002: готовые сделки stand:d_wdraw:9002 (239); стоп / ранг из N1bc — найдены у 93.3 % сделок (нет — плечо 3)
- w9003: готовые сделки stand:d_wdraw:9003 (240); стоп / ранг из N1bc — найдены у 94.6 % сделок (нет — плечо 3)
- w9004: готовые сделки stand:d_wdraw:9004 (231); стоп / ранг из N1bc — найдены у 94.4 % сделок (нет — плечо 3)
- w9005: готовые сделки stand:d_wdraw:9005 (238); стоп / ранг из N1bc — найдены у 94.5 % сделок (нет — плечо 3)
- w9006: готовые сделки stand:d_wdraw:9006 (248); стоп / ранг из N1bc — найдены у 92.7 % сделок (нет — плечо 3)
- w9007: готовые сделки stand:d_wdraw:9007 (235); стоп / ранг из N1bc — найдены у 92.8 % сделок (нет — плечо 3)
- w9008: готовые сделки stand:d_wdraw:9008 (239); стоп / ранг из N1bc — найдены у 93.3 % сделок (нет — плечо 3)
- w9009: готовые сделки stand:d_wdraw:9009 (236); стоп / ранг из N1bc — найдены у 94.1 % сделок (нет — плечо 3)
- w9010: готовые сделки stand:d_wdraw:9010 (242); стоп / ранг из N1bc — найдены у 94.6 % сделок (нет — плечо 3)
- w9011: готовые сделки stand:d_wdraw:9011 (251); стоп / ранг из N1bc — найдены у 92.8 % сделок (нет — плечо 3)
- w9012: готовые сделки stand:d_wdraw:9012 (243); стоп / ранг из N1bc — найдены у 93.0 % сделок (нет — плечо 3)
- w9013: готовые сделки stand:d_wdraw:9013 (242); стоп / ранг из N1bc — найдены у 93.0 % сделок (нет — плечо 3)
- w9014: готовые сделки stand:d_wdraw:9014 (240); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9015: готовые сделки stand:d_wdraw:9015 (234); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9016: готовые сделки stand:d_wdraw:9016 (235); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9017: готовые сделки stand:d_wdraw:9017 (247); стоп / ранг из N1bc — найдены у 92.3 % сделок (нет — плечо 3)
- w9018: готовые сделки stand:d_wdraw:9018 (249); стоп / ранг из N1bc — найдены у 92.4 % сделок (нет — плечо 3)
- w9019: готовые сделки stand:d_wdraw:9019 (231); стоп / ранг из N1bc — найдены у 92.6 % сделок (нет — плечо 3)
- w9020: готовые сделки stand:d_wdraw:9020 (242); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9021: готовые сделки stand:d_wdraw:9021 (235); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9022: готовые сделки stand:d_wdraw:9022 (251); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9023: готовые сделки stand:d_wdraw:9023 (241); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9024: готовые сделки stand:d_wdraw:9024 (241); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9025: готовые сделки stand:d_wdraw:9025 (240); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9026: готовые сделки stand:d_wdraw:9026 (255); стоп / ранг из N1bc — найдены у 93.7 % сделок (нет — плечо 3)
- w9027: готовые сделки stand:d_wdraw:9027 (242); стоп / ранг из N1bc — найдены у 93.8 % сделок (нет — плечо 3)
- w9028: готовые сделки stand:d_wdraw:9028 (249); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9029: готовые сделки stand:d_wdraw:9029 (233); стоп / ранг из N1bc — найдены у 92.7 % сделок (нет — плечо 3)
- w9030: готовые сделки stand:d_wdraw:9030 (241); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9031: готовые сделки stand:d_wdraw:9031 (243); стоп / ранг из N1bc — найдены у 92.2 % сделок (нет — плечо 3)
- w9032: готовые сделки stand:d_wdraw:9032 (246); стоп / ранг из N1bc — найдены у 91.5 % сделок (нет — плечо 3)
- w9033: готовые сделки stand:d_wdraw:9033 (247); стоп / ранг из N1bc — найдены у 93.1 % сделок (нет — плечо 3)
- w9034: готовые сделки stand:d_wdraw:9034 (232); стоп / ранг из N1bc — найдены у 92.7 % сделок (нет — плечо 3)
- w9035: готовые сделки stand:d_wdraw:9035 (252); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9036: готовые сделки stand:d_wdraw:9036 (238); стоп / ранг из N1bc — найдены у 93.7 % сделок (нет — плечо 3)
- w9037: готовые сделки stand:d_wdraw:9037 (236); стоп / ранг из N1bc — найдены у 94.5 % сделок (нет — плечо 3)
- w9038: готовые сделки stand:d_wdraw:9038 (243); стоп / ранг из N1bc — найдены у 94.7 % сделок (нет — плечо 3)
- w9039: готовые сделки stand:d_wdraw:9039 (238); стоп / ранг из N1bc — найдены у 94.1 % сделок (нет — плечо 3)
- w9040: готовые сделки stand:d_wdraw:9040 (256); стоп / ранг из N1bc — найдены у 94.1 % сделок (нет — плечо 3)
- w9041: готовые сделки stand:d_wdraw:9041 (245); стоп / ранг из N1bc — найдены у 94.7 % сделок (нет — плечо 3)
- w9042: готовые сделки stand:d_wdraw:9042 (235); стоп / ранг из N1bc — найдены у 94.9 % сделок (нет — плечо 3)
- w9043: готовые сделки stand:d_wdraw:9043 (243); стоп / ранг из N1bc — найдены у 92.2 % сделок (нет — плечо 3)
- w9044: готовые сделки stand:d_wdraw:9044 (245); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9045: готовые сделки stand:d_wdraw:9045 (248); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9046: готовые сделки stand:d_wdraw:9046 (237); стоп / ранг из N1bc — найдены у 94.1 % сделок (нет — плечо 3)
- w9047: готовые сделки stand:d_wdraw:9047 (242); стоп / ранг из N1bc — найдены у 93.8 % сделок (нет — плечо 3)
- w9048: готовые сделки stand:d_wdraw:9048 (238); стоп / ранг из N1bc — найдены у 95.0 % сделок (нет — плечо 3)
- w9049: готовые сделки stand:d_wdraw:9049 (243); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9050: готовые сделки stand:d_wdraw:9050 (242); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9051: готовые сделки stand:d_wdraw:9051 (238); стоп / ранг из N1bc — найдены у 92.0 % сделок (нет — плечо 3)
- w9052: готовые сделки stand:d_wdraw:9052 (251); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9053: готовые сделки stand:d_wdraw:9053 (245); стоп / ранг из N1bc — найдены у 92.7 % сделок (нет — плечо 3)
- w9054: готовые сделки stand:d_wdraw:9054 (253); стоп / ранг из N1bc — найдены у 94.9 % сделок (нет — плечо 3)
- w9055: готовые сделки stand:d_wdraw:9055 (245); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9056: готовые сделки stand:d_wdraw:9056 (254); стоп / ранг из N1bc — найдены у 93.3 % сделок (нет — плечо 3)
- w9057: готовые сделки stand:d_wdraw:9057 (262); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9058: готовые сделки stand:d_wdraw:9058 (235); стоп / ранг из N1bc — найдены у 94.5 % сделок (нет — плечо 3)
- w9059: готовые сделки stand:d_wdraw:9059 (238); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9060: готовые сделки stand:d_wdraw:9060 (254); стоп / ранг из N1bc — найдены у 92.1 % сделок (нет — плечо 3)
- w9061: готовые сделки stand:d_wdraw:9061 (250); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9062: готовые сделки stand:d_wdraw:9062 (244); стоп / ранг из N1bc — найдены у 94.3 % сделок (нет — плечо 3)
- w9063: готовые сделки stand:d_wdraw:9063 (240); стоп / ранг из N1bc — найдены у 93.3 % сделок (нет — плечо 3)
- w9064: готовые сделки stand:d_wdraw:9064 (250); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9065: готовые сделки stand:d_wdraw:9065 (247); стоп / ранг из N1bc — найдены у 92.7 % сделок (нет — плечо 3)
- w9066: готовые сделки stand:d_wdraw:9066 (235); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9067: готовые сделки stand:d_wdraw:9067 (246); стоп / ранг из N1bc — найдены у 93.1 % сделок (нет — плечо 3)
- w9068: готовые сделки stand:d_wdraw:9068 (237); стоп / ранг из N1bc — найдены у 92.4 % сделок (нет — плечо 3)
- w9069: готовые сделки stand:d_wdraw:9069 (252); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9070: готовые сделки stand:d_wdraw:9070 (246); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9071: готовые сделки stand:d_wdraw:9071 (233); стоп / ранг из N1bc — найдены у 94.4 % сделок (нет — плечо 3)
- w9072: готовые сделки stand:d_wdraw:9072 (225); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9073: готовые сделки stand:d_wdraw:9073 (243); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9074: готовые сделки stand:d_wdraw:9074 (243); стоп / ранг из N1bc — найдены у 92.6 % сделок (нет — плечо 3)
- w9075: готовые сделки stand:d_wdraw:9075 (242); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9076: готовые сделки stand:d_wdraw:9076 (237); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9077: готовые сделки stand:d_wdraw:9077 (246); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9078: готовые сделки stand:d_wdraw:9078 (240); стоп / ранг из N1bc — найдены у 92.1 % сделок (нет — плечо 3)
- w9079: готовые сделки stand:d_wdraw:9079 (241); стоп / ранг из N1bc — найдены у 93.8 % сделок (нет — плечо 3)
- w9080: готовые сделки stand:d_wdraw:9080 (234); стоп / ранг из N1bc — найдены у 94.4 % сделок (нет — плечо 3)
- w9081: готовые сделки stand:d_wdraw:9081 (245); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9082: готовые сделки stand:d_wdraw:9082 (248); стоп / ранг из N1bc — найдены у 95.2 % сделок (нет — плечо 3)
- w9083: готовые сделки stand:d_wdraw:9083 (253); стоп / ранг из N1bc — найдены у 93.3 % сделок (нет — плечо 3)
- w9084: готовые сделки stand:d_wdraw:9084 (246); стоп / ранг из N1bc — найдены у 94.3 % сделок (нет — плечо 3)
- w9085: готовые сделки stand:d_wdraw:9085 (248); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9086: готовые сделки stand:d_wdraw:9086 (248); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9087: готовые сделки stand:d_wdraw:9087 (245); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9088: готовые сделки stand:d_wdraw:9088 (245); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9089: готовые сделки stand:d_wdraw:9089 (241); стоп / ранг из N1bc — найдены у 92.1 % сделок (нет — плечо 3)
- w9090: готовые сделки stand:d_wdraw:9090 (250); стоп / ранг из N1bc — найдены у 92.8 % сделок (нет — плечо 3)
- w9091: готовые сделки stand:d_wdraw:9091 (251); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9092: готовые сделки stand:d_wdraw:9092 (247); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9093: готовые сделки stand:d_wdraw:9093 (243); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9094: готовые сделки stand:d_wdraw:9094 (231); стоп / ранг из N1bc — найдены у 93.1 % сделок (нет — плечо 3)
- w9095: готовые сделки stand:d_wdraw:9095 (257); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9096: готовые сделки stand:d_wdraw:9096 (246); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9097: готовые сделки stand:d_wdraw:9097 (254); стоп / ранг из N1bc — найдены у 93.7 % сделок (нет — плечо 3)
- w9098: готовые сделки stand:d_wdraw:9098 (231); стоп / ранг из N1bc — найдены у 92.2 % сделок (нет — плечо 3)
- w9099: готовые сделки stand:d_wdraw:9099 (239); стоп / ранг из N1bc — найдены у 93.7 % сделок (нет — плечо 3)
- w9100: готовые сделки stand:d_wdraw:9100 (246); стоп / ранг из N1bc — найдены у 92.7 % сделок (нет — плечо 3)
- w9101: готовые сделки stand:d_wdraw:9101 (248); стоп / ранг из N1bc — найдены у 94.4 % сделок (нет — плечо 3)
- w9102: готовые сделки stand:d_wdraw:9102 (248); стоп / ранг из N1bc — найдены у 94.4 % сделок (нет — плечо 3)
- w9103: готовые сделки stand:d_wdraw:9103 (241); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9104: готовые сделки stand:d_wdraw:9104 (237); стоп / ранг из N1bc — найдены у 94.5 % сделок (нет — плечо 3)
- w9105: готовые сделки stand:d_wdraw:9105 (246); стоп / ранг из N1bc — найдены у 94.3 % сделок (нет — плечо 3)
- w9106: готовые сделки stand:d_wdraw:9106 (238); стоп / ранг из N1bc — найдены у 95.0 % сделок (нет — плечо 3)
- w9107: готовые сделки stand:d_wdraw:9107 (240); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9108: готовые сделки stand:d_wdraw:9108 (249); стоп / ранг из N1bc — найдены у 92.8 % сделок (нет — плечо 3)
- w9109: готовые сделки stand:d_wdraw:9109 (256); стоп / ранг из N1bc — найдены у 93.8 % сделок (нет — плечо 3)
- w9110: готовые сделки stand:d_wdraw:9110 (255); стоп / ранг из N1bc — найдены у 93.3 % сделок (нет — плечо 3)
- w9111: готовые сделки stand:d_wdraw:9111 (249); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9112: готовые сделки stand:d_wdraw:9112 (244); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9113: готовые сделки stand:d_wdraw:9113 (231); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9114: готовые сделки stand:d_wdraw:9114 (241); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9115: готовые сделки stand:d_wdraw:9115 (250); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9116: готовые сделки stand:d_wdraw:9116 (234); стоп / ранг из N1bc — найдены у 94.9 % сделок (нет — плечо 3)
- w9117: готовые сделки stand:d_wdraw:9117 (243); стоп / ранг из N1bc — найдены у 92.6 % сделок (нет — плечо 3)
- w9118: готовые сделки stand:d_wdraw:9118 (241); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9119: готовые сделки stand:d_wdraw:9119 (251); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9120: готовые сделки stand:d_wdraw:9120 (241); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9121: готовые сделки stand:d_wdraw:9121 (243); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9122: готовые сделки stand:d_wdraw:9122 (239); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9123: готовые сделки stand:d_wdraw:9123 (244); стоп / ранг из N1bc — найдены у 95.1 % сделок (нет — плечо 3)
- w9124: готовые сделки stand:d_wdraw:9124 (247); стоп / ранг из N1bc — найдены у 92.7 % сделок (нет — плечо 3)
- w9125: готовые сделки stand:d_wdraw:9125 (250); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9126: готовые сделки stand:d_wdraw:9126 (250); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9127: готовые сделки stand:d_wdraw:9127 (243); стоп / ранг из N1bc — найдены у 94.7 % сделок (нет — плечо 3)
- w9128: готовые сделки stand:d_wdraw:9128 (235); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9129: готовые сделки stand:d_wdraw:9129 (238); стоп / ранг из N1bc — найдены у 94.1 % сделок (нет — плечо 3)
- w9130: готовые сделки stand:d_wdraw:9130 (234); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9131: готовые сделки stand:d_wdraw:9131 (252); стоп / ранг из N1bc — найдены у 93.7 % сделок (нет — плечо 3)
- w9132: готовые сделки stand:d_wdraw:9132 (245); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9133: готовые сделки stand:d_wdraw:9133 (252); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9134: готовые сделки stand:d_wdraw:9134 (248); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9135: готовые сделки stand:d_wdraw:9135 (236); стоп / ранг из N1bc — найдены у 92.8 % сделок (нет — плечо 3)
- w9136: готовые сделки stand:d_wdraw:9136 (245); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9137: готовые сделки stand:d_wdraw:9137 (236); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9138: готовые сделки stand:d_wdraw:9138 (241); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9139: готовые сделки stand:d_wdraw:9139 (236); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9140: готовые сделки stand:d_wdraw:9140 (233); стоп / ранг из N1bc — найдены у 94.4 % сделок (нет — плечо 3)
- w9141: готовые сделки stand:d_wdraw:9141 (240); стоп / ранг из N1bc — найдены у 93.3 % сделок (нет — плечо 3)
- w9142: готовые сделки stand:d_wdraw:9142 (247); стоп / ранг из N1bc — найдены у 94.3 % сделок (нет — плечо 3)
- w9143: готовые сделки stand:d_wdraw:9143 (242); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9144: готовые сделки stand:d_wdraw:9144 (237); стоп / ранг из N1bc — найдены у 94.9 % сделок (нет — плечо 3)
- w9145: готовые сделки stand:d_wdraw:9145 (249); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9146: готовые сделки stand:d_wdraw:9146 (246); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9147: готовые сделки stand:d_wdraw:9147 (236); стоп / ранг из N1bc — найдены у 94.1 % сделок (нет — плечо 3)
- w9148: готовые сделки stand:d_wdraw:9148 (250); стоп / ранг из N1bc — найдены у 92.4 % сделок (нет — плечо 3)
- w9149: готовые сделки stand:d_wdraw:9149 (253); стоп / ранг из N1bc — найдены у 92.5 % сделок (нет — плечо 3)
- w9150: готовые сделки stand:d_wdraw:9150 (246); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9151: готовые сделки stand:d_wdraw:9151 (229); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9152: готовые сделки stand:d_wdraw:9152 (246); стоп / ранг из N1bc — найдены у 93.1 % сделок (нет — плечо 3)
- w9153: готовые сделки stand:d_wdraw:9153 (249); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9154: готовые сделки stand:d_wdraw:9154 (234); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9155: готовые сделки stand:d_wdraw:9155 (241); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9156: готовые сделки stand:d_wdraw:9156 (233); стоп / ранг из N1bc — найдены у 94.8 % сделок (нет — плечо 3)
- w9157: готовые сделки stand:d_wdraw:9157 (240); стоп / ранг из N1bc — найдены у 93.8 % сделок (нет — плечо 3)
- w9158: готовые сделки stand:d_wdraw:9158 (246); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9159: готовые сделки stand:d_wdraw:9159 (239); стоп / ранг из N1bc — найдены у 92.1 % сделок (нет — плечо 3)
- w9160: готовые сделки stand:d_wdraw:9160 (257); стоп / ранг из N1bc — найдены у 93.8 % сделок (нет — плечо 3)
- w9161: готовые сделки stand:d_wdraw:9161 (235); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9162: готовые сделки stand:d_wdraw:9162 (243); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9163: готовые сделки stand:d_wdraw:9163 (240); стоп / ранг из N1bc — найдены у 93.3 % сделок (нет — плечо 3)
- w9164: готовые сделки stand:d_wdraw:9164 (235); стоп / ранг из N1bc — найдены у 92.8 % сделок (нет — плечо 3)
- w9165: готовые сделки stand:d_wdraw:9165 (248); стоп / ранг из N1bc — найдены у 93.5 % сделок (нет — плечо 3)
- w9166: готовые сделки stand:d_wdraw:9166 (243); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9167: готовые сделки stand:d_wdraw:9167 (258); стоп / ранг из N1bc — найдены у 93.0 % сделок (нет — плечо 3)
- w9168: готовые сделки stand:d_wdraw:9168 (252); стоп / ранг из N1bc — найдены у 94.4 % сделок (нет — плечо 3)
- w9169: готовые сделки stand:d_wdraw:9169 (245); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9170: готовые сделки stand:d_wdraw:9170 (247); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)
- w9171: готовые сделки stand:d_wdraw:9171 (238); стоп / ранг из N1bc — найдены у 95.4 % сделок (нет — плечо 3)
- w9172: готовые сделки stand:d_wdraw:9172 (239); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9173: готовые сделки stand:d_wdraw:9173 (239); стоп / ранг из N1bc — найдены у 94.1 % сделок (нет — плечо 3)
- w9174: готовые сделки stand:d_wdraw:9174 (226); стоп / ранг из N1bc — найдены у 93.4 % сделок (нет — плечо 3)
- w9175: готовые сделки stand:d_wdraw:9175 (249); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9176: готовые сделки stand:d_wdraw:9176 (253); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9177: готовые сделки stand:d_wdraw:9177 (247); стоп / ранг из N1bc — найдены у 94.3 % сделок (нет — плечо 3)
- w9178: готовые сделки stand:d_wdraw:9178 (249); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9179: готовые сделки stand:d_wdraw:9179 (241); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9180: готовые сделки stand:d_wdraw:9180 (233); стоп / ранг из N1bc — найдены у 94.4 % сделок (нет — плечо 3)
- w9181: готовые сделки stand:d_wdraw:9181 (252); стоп / ранг из N1bc — найдены у 93.7 % сделок (нет — плечо 3)
- w9182: готовые сделки stand:d_wdraw:9182 (246); стоп / ранг из N1bc — найдены у 94.3 % сделок (нет — плечо 3)
- w9183: готовые сделки stand:d_wdraw:9183 (249); стоп / ранг из N1bc — найдены у 94.0 % сделок (нет — плечо 3)
- w9184: готовые сделки stand:d_wdraw:9184 (246); стоп / ранг из N1bc — найдены у 94.3 % сделок (нет — плечо 3)
- w9185: готовые сделки stand:d_wdraw:9185 (235); стоп / ранг из N1bc — найдены у 94.5 % сделок (нет — плечо 3)
- w9186: готовые сделки stand:d_wdraw:9186 (243); стоп / ранг из N1bc — найдены у 94.7 % сделок (нет — плечо 3)
- w9187: готовые сделки stand:d_wdraw:9187 (240); стоп / ранг из N1bc — найдены у 92.5 % сделок (нет — плечо 3)
- w9188: готовые сделки stand:d_wdraw:9188 (249); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9189: готовые сделки stand:d_wdraw:9189 (240); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9190: готовые сделки stand:d_wdraw:9190 (239); стоп / ранг из N1bc — найдены у 94.6 % сделок (нет — плечо 3)
- w9191: готовые сделки stand:d_wdraw:9191 (223); стоп / ранг из N1bc — найдены у 94.2 % сделок (нет — плечо 3)
- w9192: готовые сделки stand:d_wdraw:9192 (253); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9193: готовые сделки stand:d_wdraw:9193 (234); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9194: готовые сделки stand:d_wdraw:9194 (235); стоп / ранг из N1bc — найдены у 93.6 % сделок (нет — плечо 3)
- w9195: готовые сделки stand:d_wdraw:9195 (237); стоп / ранг из N1bc — найдены у 93.7 % сделок (нет — плечо 3)
- w9196: готовые сделки stand:d_wdraw:9196 (253); стоп / ранг из N1bc — найдены у 93.3 % сделок (нет — плечо 3)
- w9197: готовые сделки stand:d_wdraw:9197 (234); стоп / ранг из N1bc — найдены у 93.2 % сделок (нет — плечо 3)
- w9198: готовые сделки stand:d_wdraw:9198 (241); стоп / ранг из N1bc — найдены у 93.8 % сделок (нет — плечо 3)
- w9199: готовые сделки stand:d_wdraw:9199 (253); стоп / ранг из N1bc — найдены у 92.9 % сделок (нет — плечо 3)
- w9999: готовые сделки stand:d_wdraw:9999 (313); стоп / ранг из N1bc — найдены у 93.9 % сделок (нет — плечо 3)

| цепочка | ряды · способ | лимит · приоритет | плечо (мед, p10–p90) | гейт | 2022: Σ · PF · N | 2023 | 2024 | 2025 | PF ср / мин | USDT/год | N/год | DD закр. / экв. | пик маржи | доход K2 / **K2′** | ликв. IS N (доля) · Σ | пропуски: лимит / пара / пауза | 2026: Σ · PF · DD экв. · доля 5–6 фев | контроль |
|---|---|---|---|---|---|---|---|---|---|---:|---:|---|---:|---|---|---|---|---|
| op|K1 | op_K1 · G1 | 8 · rank | 5 (5–5) | A | 1 900 · 1.45 · 149 | 1 169 · 1.36 · 193 | 5 517 · 2.35 · 335 | 2 728 · 1.71 · 229 | 1.72 / 1.36 | 2 828 | 226 | 1 276 / 1 523 | 2 500 | 56.0 / **51.0 %** | 1 (0.11 %) · -401 | 70 / 0 / 0 | 139 · 1.04 · 1 399 · -6 % | — |
| op|N1 | op_N1 · G1 | 6 · rank | 7 (4–9) | M | 1 298 · 1.59 · 66 | 2 007 · 1.93 · 90 | 5 310 · 2.83 · 184 | 2 789 · 2.02 · 124 | 2.09 / 1.59 | 2 851 | 116 | 995 / 1 133 | 1 900 | 73.3 / **68.4 %** | 0 (0.00 %) · 0 | 73 / 0 / 0 | 261 · 1.08 · 1 736 · -1 % | — |
| op|N1b | op_N1b · G1 | 4 · rank | 7 (3–9) | M | 842 · 1.66 · 70 | 1 273 · 1.89 · 94 | 3 020 · 2.56 · 176 | 1 698 · 1.93 · 124 | 2.01 / 1.66 | 1 708 | 116 | 535 / 577 | 800 | 91.3 / **87.5 %** | 0 (0.00 %) · 0 | 111 / 0 / 0 | 437 · 1.22 · 941 · -8 % | — |
| w|0|999 | w999 · G1 | 8 · rank | 5 (5–5) | M | 1 503 · 1.41 · 115 | 1 667 · 1.85 · 138 | 4 331 · 2.47 · 255 | 2 641 · 2.09 · 169 | 1.95 / 1.41 | 2 535 | 169 | 1 263 / 1 415 | 2 500 | 50.4 / **47.6 %** | 1 (0.15 %) · -401 | 62 / 0 / 0 | 472 · 1.21 · 1 114 · -6 % | — |
| w|1|999 | w1999 · G1 | 8 · rank | 5 (5–5) | M | 1 555 · 1.51 · 98 | 1 727 · 2.33 · 104 | 4 100 · 2.82 · 210 | 2 428 · 2.21 · 141 | 2.22 / 1.51 | 2 453 | 138 | 1 029 / 1 092 | 2 500 | 53.8 / **52.4 %** | 1 (0.18 %) · -401 | 55 / 0 / 0 | -50 · 0.98 · 1 114 · -6 % | — |
| w|2|999 | w2999 · G1 | 8 · rank | 5 (5–5) | M | 1 058 · 1.40 · 81 | 1 344 · 2.32 · 83 | 3 644 · 3.11 · 161 | 2 346 · 2.72 · 114 | 2.39 / 1.40 | 2 098 | 110 | 1 117 / 1 138 | 2 500 | 44.3 / **43.9 %** | 1 (0.23 %) · -401 | 53 / 0 / 0 | 282 · 1.17 · 1 104 · -17 % | — |
| w|3|999 | w3999 · G1 | 8 · rank | 5 (5–5) | M | 1 279 · 1.87 · 58 | 536 · 1.79 · 49 | 2 868 · 3.49 · 105 | 1 189 · 1.95 · 74 | 2.27 / 1.79 | 1 468 | 72 | 1 002 / 1 063 | 2 400 | 33.3 / **32.4 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | 197 · 1.15 · 799 · -23 % | — |
| w|4|999 | w4999 · G1 | 8 · rank | 5 (5–5) | ✗ | 97 · 1.07 · 38 | 429 · 2.11 · 32 | 2 602 · 4.57 · 73 | 980 · 2.39 · 48 | 2.53 / 1.07 | 1 027 | 48 | 964 / 1 173 | 2 400 | 23.7 / **21.6 %** | 0 (0.00 %) · 0 | 34 / 0 / 0 | -160 · 0.80 · 430 · -34 % | — |
| w|5|999 | w5999 · G1 | 6 · rank | 7 (4–8) | M | 757 · 1.35 · 53 | 1 820 · 3.80 · 47 | 4 255 · 3.42 · 135 | 1 889 · 1.92 · 94 | 2.62 / 1.35 | 2 180 | 82 | 1 289 / 1 437 | 1 900 | 48.7 / **45.7 %** | 0 (0.00 %) · 0 | 65 / 0 / 0 | 410 · 1.18 · 1 280 · 4 % | — |
| w|6|0 | w6000 · G1 | 6 · rank | 6 (4–8) | ✗ | -28 · 0.98 · 31 | 912 · ∞ · 19 | 2 722 · 3.92 · 67 | 881 · 1.83 · 48 | 2.24 / 0.98 | 1 122 | 41 | 1 104 / 1 246 | 1 900 | 27.3 / **25.5 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -251 · 0.84 · 1 375 · -15 % | — |
| w|6|1 | w6001 · G1 | 6 · rank | 6 (4–8) | ✗ | 163 · 1.14 · 30 | 1 208 · ∞ · 21 | 3 085 · 4.51 · 73 | 1 207 · 2.34 · 46 | 2.66 / 1.14 | 1 416 | 42 | 831 / 984 | 1 800 | 40.9 / **37.6 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | -291 · 0.81 · 1 128 · -1 % | — |
| w|6|2 | w6002 · G1 | 6 · rank | 6 (4–8) | ✗ | -48 · 0.97 · 31 | 933 · ∞ · 18 | 2 402 · 4.37 · 63 | 1 197 · 2.70 · 44 | 2.68 / 0.97 | 1 121 | 39 | 1 139 / 1 337 | 2 000 | 26.2 / **24.0 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -94 · 0.94 · 1 375 · -15 % | — |
| w|6|3 | w6003 · G1 | 6 · rank | 6 (4–8) | M | 955 · 2.09 · 32 | 687 · ∞ · 15 | 3 109 · 8.66 · 63 | 723 · 1.59 · 48 | 4.11 / 1.59 | 1 368 | 40 | 753 / 881 | 1 800 | 41.4 / **38.4 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 329 · 1.25 · 940 · -22 % | — |
| w|6|4 | w6004 · G1 | 6 · rank | 6 (4–8) | M | 787 · 1.68 · 32 | 1 050 · ∞ · 17 | 3 496 · 9.35 · 69 | 636 · 1.58 · 41 | 4.20 / 1.58 | 1 492 | 40 | 1 046 / 1 048 | 1 800 | 38.3 / **38.3 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 223 · 1.20 · 933 · -22 % | — |
| w|6|5 | w6005 · G1 | 6 · rank | 6 (4–8) | M | 351 · 1.24 · 33 | 697 · ∞ · 14 | 2 987 · 5.44 · 69 | 1 425 · 4.05 · 43 | 3.58 / 1.24 | 1 365 | 40 | 1 046 / 1 201 | 1 800 | 35.1 / **32.5 %** | 0 (0.00 %) · 0 | 34 / 0 / 0 | -3 · 1.00 · 933 · -1 % | — |
| w|6|6 | w6006 · G1 | 6 · rank | 6 (4–8) | M | 647 · 1.57 · 31 | 847 · ∞ · 16 | 2 794 · 4.05 · 67 | 1 296 · 2.54 · 50 | 2.72 / 1.57 | 1 396 | 41 | 1 106 / 1 234 | 1 800 | 34.8 / **32.7 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 247 · 1.19 · 1 096 · -19 % | — |
| w|6|7 | w6007 · G1 | 6 · rank | 6 (4–8) | ✗ | 201 · 1.14 · 29 | 687 · ∞ · 14 | 2 800 · 5.22 · 67 | 717 · 1.61 · 47 | 2.66 / 1.14 | 1 101 | 39 | 1 171 / 1 304 | 1 800 | 26.6 / **25.0 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -233 · 0.85 · 933 · -1 % | — |
| w|6|8 | w6008 · G1 | 6 · rank | 6 (4–8) | M | 556 · 1.48 · 29 | 842 · ∞ · 15 | 2 860 · 5.18 · 67 | 1 611 · 4.34 · 47 | 3.67 / 1.48 | 1 467 | 40 | 770 / 779 | 1 800 | 43.9 / **43.7 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -96 · 0.94 · 1 375 · -1 % | — |
| w|6|9 | w6009 · G1 | 6 · rank | 6 (4–8) | ✗ | 123 · 1.09 · 31 | 923 · ∞ · 17 | 2 786 · 4.35 · 68 | 1 328 · 2.72 · 46 | 2.72 / 1.09 | 1 290 | 40 | 1 227 / 1 362 | 1 800 | 30.3 / **28.5 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | 445 · 1.42 · 915 · -22 % | — |
| w|6|10 | w6010 · G1 | 6 · rank | 6 (4–8) | M | 611 · 1.52 · 32 | 1 135 · ∞ · 19 | 2 782 · 5.46 · 69 | 1 215 · 2.56 · 47 | 3.18 / 1.52 | 1 436 | 42 | 769 / 922 | 1 800 | 43.0 / **39.4 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | 353 · 1.34 · 933 · -22 % | — |
| w|6|11 | w6011 · G1 | 6 · rank | 6 (4–8) | A | 387 · 1.33 · 30 | 1 009 · ∞ · 18 | 2 671 · 3.88 · 68 | 467 · 1.34 · 51 | 2.18 / 1.33 | 1 133 | 42 | 849 / 988 | 1 800 | 32.4 / **30.0 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -100 · 0.94 · 1 128 · -18 % | — |
| w|6|12 | w6012 · G1 | 6 · rank | 6 (4–8) | M | 369 · 1.32 · 31 | 696 · ∞ · 14 | 2 608 · 4.00 · 70 | 1 134 · 2.25 · 48 | 2.52 / 1.32 | 1 202 | 41 | 893 / 1 033 | 1 800 | 33.5 / **31.1 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 136 · 1.09 · 915 · -1 % | — |
| w|6|13 | w6013 · G1 | 6 · rank | 6 (4–8) | M | 799 · 1.69 · 31 | 972 · ∞ · 19 | 2 167 · 3.21 · 65 | 1 095 · 2.12 · 50 | 2.34 / 1.69 | 1 258 | 41 | 855 / 864 | 1 900 | 34.9 / **34.7 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -317 · 0.81 · 1 375 · -1 % | — |
| w|6|14 | w6014 · G1 | 6 · rank | 6 (4–8) | M | 710 · 1.61 · 34 | 951 · ∞ · 18 | 3 200 · 8.98 · 64 | 1 283 · 2.49 · 49 | 4.36 / 1.61 | 1 536 | 41 | 1 022 / 1 158 | 2 000 | 38.0 / **35.6 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | 398 · 1.33 · 1 375 · -15 % | — |
| w|6|15 | w6015 · G1 | 6 · rank | 6 (4–8) | ✗ | 199 · 1.14 · 33 | 1 021 · ∞ · 17 | 2 763 · 5.05 · 65 | 1 004 · 2.20 · 49 | 2.79 / 1.14 | 1 247 | 41 | 1 043 / 1 191 | 1 800 | 32.1 / **29.8 %** | 0 (0.00 %) · 0 | 23 / 0 / 0 | 443 · 1.42 · 933 · -22 % | — |
| w|6|16 | w6016 · G1 | 6 · rank | 6 (4–8) | M | 791 · 1.69 · 33 | 992 · ∞ · 15 | 3 351 · 10.98 · 66 | 943 · 1.85 · 49 | 4.84 / 1.69 | 1 519 | 41 | 1 010 / 1 138 | 1 800 | 39.8 / **37.3 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 362 · 1.35 · 933 · -22 % | — |
| w|6|17 | w6017 · G1 | 6 · rank | 6 (4–8) | A | 350 · 1.24 · 33 | 834 · ∞ · 17 | 2 840 · 5.65 · 68 | 645 · 1.49 · 49 | 2.79 / 1.24 | 1 167 | 42 | 1 108 / 1 122 | 1 800 | 29.1 / **28.9 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -367 · 0.78 · 1 375 · -1 % | — |
| w|6|18 | w6018 · G1 | 6 · rank | 6 (4–8) | ✗ | 135 · 1.09 · 30 | 912 · ∞ · 17 | 2 642 · 4.67 · 68 | 657 · 1.67 · 43 | 2.48 / 1.09 | 1 087 | 40 | 1 132 / 1 150 | 1 800 | 26.7 / **26.5 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -280 · 0.85 · 1 181 · -1 % | — |
| w|6|19 | w6019 · G1 | 6 · rank | 6 (4–8) | ✗ | 119 · 1.10 · 29 | 899 · ∞ · 18 | 2 912 · 10.07 · 61 | 599 · 1.45 · 48 | 4.21 / 1.10 | 1 133 | 39 | 980 / 988 | 1 800 | 30.1 / **30.0 %** | 0 (0.00 %) · 0 | 22 / 0 / 0 | -171 · 0.90 · 1 182 · -1 % | — |
| w|6|20 | w6020 · G1 | 6 · rank | 6 (4–8) | M | 342 · 1.24 · 34 | 924 · ∞ · 18 | 2 591 · 5.28 · 63 | 1 158 · 2.09 · 54 | 2.87 / 1.24 | 1 254 | 42 | 1 102 / 1 243 | 1 800 | 31.3 / **29.2 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 81 · 1.08 · 693 · -29 % | — |
| w|6|21 | w6021 · G1 | 6 · rank | 6 (4–8) | M | 391 · 1.27 · 32 | 684 · ∞ · 15 | 3 041 · 7.88 · 64 | 1 040 · 2.21 · 45 | 3.79 / 1.27 | 1 289 | 39 | 1 046 / 1 187 | 1 800 | 33.1 / **30.9 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -150 · 0.91 · 933 · -1 % | — |
| w|6|22 | w6022 · G1 | 6 · rank | 6 (4–8) | ✗ | 213 · 1.15 · 31 | 842 · ∞ · 17 | 3 370 · 6.15 · 74 | 1 315 · 2.87 · 47 | 3.39 / 1.15 | 1 435 | 42 | 1 036 / 1 171 | 1 800 | 37.1 / **34.6 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | 383 · 1.34 · 1 129 · -1 % | — |
| w|6|23 | w6023 · G1 | 6 · rank | 6 (4–8) | M | 630 · 1.55 · 31 | 902 · ∞ · 16 | 2 604 · 3.72 · 73 | 1 667 · 3.88 · 46 | 3.05 / 1.55 | 1 451 | 42 | 833 / 968 | 1 800 | 41.8 / **38.8 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | -426 · 0.76 · 1 201 · -1 % | — |
| w|6|24 | w6024 · G1 | 6 · rank | 6 (4–8) | M | 636 · 1.56 · 29 | 1 051 · ∞ · 18 | 2 420 · 3.45 · 71 | 1 109 · 2.20 · 49 | 2.41 / 1.56 | 1 304 | 42 | 769 / 902 | 1 800 | 39.1 / **36.2 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -147 · 0.90 · 1 396 · -15 % | — |
| w|6|25 | w6025 · G1 | 6 · rank | 6 (4–8) | ✗ | 198 · 1.14 · 31 | 966 · ∞ · 16 | 2 408 · 3.80 · 63 | 1 479 · 3.29 · 51 | 2.74 / 1.14 | 1 263 | 40 | 1 046 / 1 181 | 1 800 | 32.5 / **30.3 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | 326 · 1.25 · 933 · -22 % | — |
| w|6|26 | w6026 · G1 | 6 · rank | 6 (4–8) | ✗ | 79 · 1.06 · 32 | 1 086 · ∞ · 21 | 2 781 · 4.09 · 70 | 1 602 · 3.85 · 45 | 3.00 / 1.06 | 1 387 | 42 | 1 108 / 1 263 | 1 800 | 34.5 / **32.1 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | 190 · 1.14 · 1 181 · -17 % | — |
| w|6|27 | w6027 · G1 | 6 · rank | 6 (4–8) | M | 371 · 1.32 · 31 | 768 · ∞ · 15 | 2 853 · 8.16 · 64 | 1 427 · 2.86 · 49 | 4.12 / 1.32 | 1 355 | 40 | 1 097 / 1 233 | 1 800 | 33.9 / **31.8 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 128 · 1.09 · 1 375 · -1 % | — |
| w|6|28 | w6028 · G1 | 6 · rank | 6 (4–8) | M | 359 · 1.31 · 31 | 881 · ∞ · 17 | 2 752 · 5.45 · 69 | 1 030 · 1.84 · 49 | 2.87 / 1.31 | 1 255 | 42 | 1 046 / 1 057 | 1 800 | 32.3 / **32.1 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -61 · 0.96 · 1 128 · -18 % | — |
| w|6|29 | w6029 · G1 | 6 · rank | 6 (4–8) | M | 316 · 1.22 · 33 | 652 · ∞ · 13 | 2 840 · 5.92 · 64 | 1 098 · 2.29 · 46 | 3.14 / 1.22 | 1 226 | 39 | 1 016 / 1 149 | 1 800 | 32.0 / **29.9 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -20 · 0.98 · 920 · -22 % | — |
| w|6|30 | w6030 · G1 | 6 · rank | 6 (4–8) | ✗ | 44 · 1.03 · 31 | 915 · ∞ · 17 | 2 896 · 4.96 · 69 | 1 273 · 3.07 · 46 | 3.02 / 1.03 | 1 282 | 41 | 1 052 / 1 199 | 1 800 | 32.8 / **30.5 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -460 · 0.74 · 1 149 · -1 % | — |
| w|6|31 | w6031 · G1 | 6 · rank | 6 (4–8) | ✗ | 175 · 1.12 · 31 | 569 · ∞ · 13 | 2 490 · 3.57 · 68 | 765 · 1.79 · 45 | 2.16 / 1.12 | 1 000 | 39 | 1 126 / 1 139 | 1 800 | 24.7 / **24.5 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -293 · 0.84 · 1 375 · -15 % | — |
| w|6|32 | w6032 · G1 | 6 · rank | 6 (4–8) | ✗ | 64 · 1.04 · 32 | 867 · ∞ · 18 | 2 608 · 3.97 · 68 | 1 147 · 2.10 · 52 | 2.37 / 1.04 | 1 172 | 42 | 1 030 / 1 046 | 1 900 | 29.6 / **29.3 %** | 0 (0.00 %) · 0 | 20 / 0 / 0 | -412 · 0.77 · 1 114 · -1 % | — |
| w|6|33 | w6033 · G1 | 6 · rank | 6 (4–8) | ✗ | 230 · 1.16 · 33 | 898 · ∞ · 17 | 3 225 · 5.96 · 67 | 1 225 · 2.40 · 50 | 3.17 / 1.16 | 1 394 | 42 | 1 036 / 1 171 | 1 800 | 36.0 / **33.7 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -269 · 0.83 · 1 181 · -1 % | — |
| w|6|34 | w6034 · G1 | 6 · rank | 6 (4–8) | ✗ | 12 · 1.01 · 29 | 1 078 · ∞ · 17 | 2 963 · 6.18 · 66 | 1 034 · 2.16 · 46 | 3.12 / 1.01 | 1 272 | 40 | 1 191 / 1 210 | 2 100 | 28.4 / **28.1 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | -228 · 0.85 · 1 129 · -1 % | — |
| w|6|35 | w6035 · G1 | 6 · rank | 6 (4–8) | M | 371 · 1.26 · 32 | 945 · ∞ · 17 | 2 933 · 5.76 · 65 | 1 371 · 2.50 · 52 | 3.17 / 1.26 | 1 405 | 42 | 1 038 / 1 172 | 1 800 | 36.3 / **33.9 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -472 · 0.74 · 1 181 · -1 % | — |
| w|6|36 | w6036 · G1 | 6 · rank | 6 (4–8) | ✗ | 143 · 1.12 · 28 | 944 · ∞ · 16 | 2 235 · 3.27 · 66 | 1 549 · 4.16 · 51 | 2.85 / 1.12 | 1 218 | 40 | 849 / 984 | 1 800 | 34.8 / **32.3 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -9 · 0.99 · 1 375 · -15 % | — |
| w|6|37 | w6037 · G1 | 6 · rank | 6 (4–8) | M | 328 · 1.29 · 29 | 1 128 · ∞ · 18 | 2 812 · 5.19 · 68 | 1 184 · 2.33 · 45 | 2.94 / 1.29 | 1 363 | 40 | 1 106 / 1 243 | 1 900 | 33.1 / **31.1 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | 404 · 1.34 · 1 149 · -1 % | — |
| w|6|38 | w6038 · G1 | 6 · rank | 6 (4–8) | ✗ | 89 · 1.08 · 29 | 972 · ∞ · 17 | 3 146 · 5.64 · 72 | 1 427 · 3.08 · 46 | 3.27 / 1.08 | 1 408 | 41 | 759 / 894 | 1 800 | 42.4 / **39.3 %** | 0 (0.00 %) · 0 | 35 / 0 / 0 | -221 · 0.85 · 1 375 · -1 % | — |
| w|6|39 | w6039 · G1 | 6 · rank | 6 (4–8) | M | 302 · 1.26 · 30 | 1 070 · ∞ · 17 | 2 680 · 5.37 · 60 | 1 439 · 2.92 · 48 | 3.18 / 1.26 | 1 373 | 39 | 964 / 1 101 | 1 800 | 36.8 / **34.3 %** | 0 (0.00 %) · 0 | 38 / 0 / 0 | 61 · 1.04 · 1 181 · -17 % | — |
| w|6|40 | w6040 · G1 | 6 · rank | 6 (4–8) | ✗ | 6 · 1.00 · 31 | 972 · ∞ · 19 | 3 909 · 11.00 · 75 | 1 411 · 3.20 · 49 | 5.07 / 1.00 | 1 574 | 44 | 1 176 / 1 315 | 1 800 | 37.9 / **35.5 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -202 · 0.88 · 1 128 · -1 % | — |
| w|6|41 | w6041 · G1 | 6 · rank | 6 (4–8) | ✗ | 25 · 1.02 · 30 | 987 · ∞ · 22 | 3 353 · 9.22 · 68 | 1 347 · 3.78 · 45 | 4.67 / 1.02 | 1 428 | 41 | 1 118 / 1 132 | 1 800 | 35.4 / **35.1 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | 131 · 1.10 · 1 128 · -18 % | — |
| w|6|42 | w6042 · G1 | 6 · rank | 6 (4–8) | M | 291 · 1.25 · 31 | 1 293 · ∞ · 21 | 2 695 · 4.74 · 66 | 1 654 · 5.01 · 45 | 3.67 / 1.25 | 1 483 | 41 | 831 / 972 | 1 800 | 42.9 / **39.6 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -110 · 0.92 · 1 181 · -17 % | — |
| w|6|43 | w6043 · G1 | 6 · rank | 6 (4–8) | ✗ | 68 · 1.05 · 29 | 1 030 · ∞ · 18 | 2 299 · 3.57 · 63 | 902 · 1.85 · 45 | 2.16 / 1.05 | 1 075 | 39 | 1 024 / 1 159 | 1 800 | 27.9 / **26.1 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | 227 · 1.17 · 1 201 · -17 % | — |
| w|6|44 | w6044 · G1 | 6 · rank | 6 (4–8) | M | 344 · 1.30 · 31 | 1 024 · ∞ · 19 | 2 796 · 5.36 · 62 | 926 · 1.83 · 49 | 2.83 / 1.30 | 1 273 | 40 | 1 113 / 1 114 | 1 800 | 31.6 / **31.6 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | 170 · 1.13 · 1 110 · -18 % | — |
| w|6|45 | w6045 · G1 | 6 · rank | 6 (4–8) | M | 789 · 1.89 · 31 | 1 265 · ∞ · 22 | 2 791 · 4.36 · 70 | 1 399 · 3.47 · 50 | 3.24 / 1.89 | 1 561 | 43 | 771 / 899 | 1 900 | 45.3 / **42.2 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -328 · 0.79 · 1 201 · -1 % | — |
| w|6|46 | w6046 · G1 | 6 · rank | 6 (4–8) | M | 492 · 1.34 · 34 | 1 046 · ∞ · 18 | 2 869 · 5.35 · 67 | 1 131 · 2.37 · 46 | 3.02 / 1.34 | 1 385 | 41 | 1 043 / 1 178 | 1 800 | 35.6 / **33.3 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | 44 · 1.04 · 672 · -30 % | — |
| w|6|47 | w6047 · G1 | 6 · rank | 6 (4–8) | M | 586 · 1.51 · 31 | 1 003 · ∞ · 16 | 2 605 · 4.80 · 67 | 1 546 · 3.67 · 49 | 3.33 / 1.51 | 1 435 | 41 | 783 / 792 | 1 800 | 42.6 / **42.4 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -271 · 0.84 · 1 396 · -1 % | — |
| w|6|48 | w6048 · G1 | 6 · rank | 6 (4–8) | ✗ | -48 · 0.97 · 31 | 949 · ∞ · 19 | 3 431 · 13.49 · 62 | 1 521 · 3.67 · 48 | 6.04 / 0.97 | 1 463 | 40 | 1 094 / 1 229 | 1 800 | 36.7 / **34.4 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 416 · 1.39 · 915 · -22 % | — |
| w|6|49 | w6049 · G1 | 6 · rank | 6 (4–8) | M | 1 036 · 2.19 · 31 | 1 159 · ∞ · 19 | 3 055 · 7.83 · 69 | 1 007 · 2.00 · 49 | 4.01 / 2.00 | 1 564 | 42 | 829 / 957 | 2 000 | 42.8 / **40.0 %** | 0 (0.00 %) · 0 | 19 / 0 / 0 | 261 · 1.17 · 1 114 · -1 % | — |
| w|6|50 | w6050 · G1 | 6 · rank | 6 (4–8) | ✗ | -83 · 0.94 · 29 | 1 104 · ∞ · 20 | 3 003 · 5.86 · 68 | 1 088 · 2.68 · 47 | 3.16 / 0.94 | 1 278 | 41 | 1 038 / 1 193 | 1 800 | 33.0 / **30.5 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | 354 · 1.32 · 672 · -1 % | — |
| w|6|51 | w6051 · G1 | 6 · rank | 6 (4–8) | M | 808 · 1.71 · 33 | 757 · ∞ · 15 | 2 705 · 4.99 · 64 | 796 · 1.70 · 50 | 2.80 / 1.70 | 1 267 | 40 | 934 / 1 062 | 1 800 | 34.5 / **32.3 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -446 · 0.73 · 1 376 · -1 % | — |
| w|6|52 | w6052 · G1 | 6 · rank | 6 (4–8) | M | 487 · 1.34 · 34 | 1 038 · ∞ · 18 | 3 435 · 5.97 · 71 | 1 369 · 2.99 · 47 | 3.44 / 1.34 | 1 582 | 42 | 1 038 / 1 172 | 1 800 | 40.8 / **38.2 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | 98 · 1.07 · 940 · -1 % | — |
| w|6|53 | w6053 · G1 | 6 · rank | 6 (4–8) | M | 369 · 1.26 · 32 | 935 · ∞ · 19 | 3 141 · 5.07 · 66 | 1 348 · 2.39 · 51 | 2.91 / 1.26 | 1 448 | 42 | 1 114 / 1 121 | 1 800 | 36.0 / **35.8 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -72 · 0.95 · 933 · -1 % | — |
| w|6|54 | w6054 · G1 | 6 · rank | 6 (4–8) | M | 653 · 1.58 · 32 | 1 042 · ∞ · 19 | 3 480 · 9.71 · 70 | 1 332 · 2.76 · 50 | 4.68 / 1.58 | 1 626 | 43 | 1 097 / 1 224 | 1 800 | 40.7 / **38.3 %** | 0 (0.00 %) · 0 | 34 / 0 / 0 | 154 · 1.12 · 933 · -1 % | — |
| w|6|55 | w6055 · G1 | 6 · rank | 6 (4–8) | M | 389 · 1.34 · 31 | 810 · ∞ · 17 | 2 864 · 4.54 · 65 | 1 834 · 5.12 · 50 | 3.67 / 1.34 | 1 474 | 41 | 752 / 761 | 1 800 | 44.6 / **44.4 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -454 · 0.74 · 1 201 · -1 % | — |
| w|6|56 | w6056 · G1 | 6 · rank | 6 (4–8) | ✗ | 254 · 1.18 · 32 | 1 144 · ∞ · 18 | 2 825 · 4.23 · 69 | 1 675 · 3.92 · 50 | 3.11 / 1.18 | 1 474 | 42 | 1 112 / 1 247 | 1 800 | 36.6 / **34.3 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | 454 · 1.37 · 933 · -1 % | — |
| w|6|57 | w6057 · G1 | 6 · rank | 6 (4–8) | M | 372 · 1.32 · 32 | 959 · ∞ · 19 | 3 117 · 8.36 · 73 | 1 261 · 2.31 · 51 | 4.00 / 1.32 | 1 427 | 44 | 825 / 960 | 1 800 | 41.4 / **38.4 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -682 · 0.66 · 1 375 · -1 % | — |
| w|6|58 | w6058 · G1 | 6 · rank | 6 (4–8) | ✗ | 21 · 1.01 · 31 | 1 177 · ∞ · 19 | 2 881 · 5.18 · 69 | 529 · 1.51 · 45 | 2.57 / 1.01 | 1 152 | 41 | 1 075 / 1 214 | 1 800 | 29.2 / **27.2 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | 793 · 2.03 · 933 · -22 % | — |
| w|6|59 | w6059 · G1 | 6 · rank | 6 (4–8) | M | 408 · 1.36 · 28 | 946 · ∞ · 14 | 2 667 · 4.03 · 69 | 1 071 · 2.19 · 49 | 2.53 / 1.36 | 1 273 | 40 | 1 106 / 1 234 | 1 800 | 31.7 / **29.8 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 80 · 1.05 · 1 110 · -18 % | — |
| w|6|60 | w6060 · G1 | 6 · rank | 6 (4–8) | M | 386 · 1.27 · 33 | 1 012 · ∞ · 19 | 2 622 · 3.79 · 73 | 854 · 1.81 · 45 | 2.29 / 1.27 | 1 218 | 42 | 1 112 / 1 247 | 1 800 | 30.3 / **28.4 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -30 · 0.98 · 1 110 · -18 % | — |
| w|6|61 | w6061 · G1 | 6 · rank | 6 (4–8) | M | 763 · 1.88 · 30 | 1 076 · ∞ · 20 | 2 843 · 3.97 · 69 | 888 · 1.80 · 49 | 2.55 / 1.80 | 1 392 | 42 | 763 / 899 | 1 800 | 41.9 / **38.7 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | -64 · 0.96 · 919 · -1 % | — |
| w|6|62 | w6062 · G1 | 6 · rank | 6 (4–8) | M | 561 · 1.49 · 33 | 855 · ∞ · 17 | 2 820 · 5.16 · 69 | 1 384 · 2.43 · 54 | 3.03 / 1.49 | 1 405 | 43 | 1 103 / 1 104 | 1 800 | 35.1 / **35.0 %** | 0 (0.00 %) · 0 | 23 / 0 / 0 | 31 · 1.02 · 1 149 · -1 % | — |
| w|6|63 | w6063 · G1 | 6 · rank | 6 (4–8) | M | 760 · 1.66 · 31 | 1 334 · ∞ · 23 | 2 739 · 4.05 · 66 | 1 290 · 2.61 · 49 | 2.77 / 1.66 | 1 531 | 42 | 681 / 816 | 1 900 | 46.9 / **43.3 %** | 0 (0.00 %) · 0 | 23 / 0 / 0 | -185 · 0.87 · 1 110 · -1 % | — |
| w|6|64 | w6064 · G1 | 6 · rank | 6 (4–8) | M | 681 · 1.58 · 32 | 1 021 · ∞ · 19 | 2 484 · 3.73 · 64 | 1 083 · 2.07 · 50 | 2.46 / 1.58 | 1 317 | 41 | 686 / 762 | 1 800 | 41.5 / **39.6 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -115 · 0.93 · 919 · -1 % | — |
| w|6|65 | w6065 · G1 | 6 · rank | 6 (4–8) | M | 363 · 1.32 · 33 | 1 018 · ∞ · 20 | 2 586 · 4.91 · 59 | 1 044 · 2.00 · 49 | 2.74 / 1.32 | 1 253 | 40 | 1 088 / 1 216 | 1 800 | 31.5 / **29.6 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | -236 · 0.86 · 1 375 · -15 % | — |
| w|6|66 | w6066 · G1 | 6 · rank | 6 (4–8) | ✗ | 91 · 1.07 · 28 | 1 081 · ∞ · 17 | 2 602 · 3.96 · 67 | 1 257 · 2.65 · 46 | 2.56 / 1.07 | 1 258 | 40 | 1 171 / 1 304 | 1 800 | 30.4 / **28.5 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -484 · 0.72 · 1 357 · -15 % | — |
| w|6|67 | w6067 · G1 | 6 · rank | 6 (4–8) | M | 429 · 1.38 · 31 | 1 037 · ∞ · 18 | 2 749 · 3.96 · 72 | 1 142 · 2.27 · 48 | 2.54 / 1.38 | 1 339 | 42 | 950 / 1 083 | 1 800 | 36.2 / **33.8 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | -505 · 0.72 · 1 375 · -15 % | — |
| w|6|68 | w6068 · G1 | 6 · rank | 6 (4–8) | ✗ | 228 · 1.16 · 32 | 899 · ∞ · 16 | 2 759 · 4.16 · 70 | 672 · 1.59 · 45 | 2.30 / 1.16 | 1 139 | 41 | 1 036 / 1 169 | 1 800 | 29.4 / **27.5 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -119 · 0.91 · 933 · -22 % | — |
| w|6|69 | w6069 · G1 | 6 · rank | 6 (4–8) | M | 683 · 1.77 · 32 | 1 161 · ∞ · 19 | 3 253 · 5.87 · 76 | 1 086 · 2.14 · 45 | 3.26 / 1.77 | 1 546 | 43 | 834 / 844 | 1 800 | 44.6 / **44.3 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 143 · 1.12 · 868 · -23 % | — |
| w|6|70 | w6070 · G1 | 6 · rank | 6 (4–8) | M | 625 · 1.55 · 33 | 948 · ∞ · 17 | 3 047 · 5.57 · 70 | 1 335 · 2.80 · 47 | 3.30 / 1.55 | 1 489 | 42 | 1 106 / 1 234 | 1 800 | 37.1 / **34.9 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -211 · 0.86 · 1 201 · -1 % | — |
| w|6|71 | w6071 · G1 | 6 · rank | 6 (4–8) | M | 455 · 1.39 · 30 | 1 135 · ∞ · 19 | 3 005 · 5.71 · 64 | 1 385 · 3.00 · 45 | 3.37 / 1.39 | 1 495 | 40 | 843 / 978 | 1 800 | 42.9 / **39.8 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | 104 · 1.08 · 1 375 · -15 % | — |
| w|6|72 | w6072 · G1 | 6 · rank | 6 (4–8) | M | 816 · 1.95 · 29 | 689 · ∞ · 13 | 2 659 · 5.52 · 66 | 1 764 · 4.15 · 51 | 3.87 / 1.95 | 1 482 | 40 | 684 / 811 | 1 800 | 46.8 / **43.3 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | -288 · 0.79 · 1 110 · -1 % | — |
| w|6|73 | w6073 · G1 | 6 · rank | 6 (4–8) | M | 843 · 1.73 · 32 | 932 · ∞ · 17 | 2 664 · 5.14 · 64 | 1 038 · 2.27 · 46 | 3.04 / 1.73 | 1 369 | 40 | 681 / 816 | 1 800 | 43.3 / **39.9 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -217 · 0.87 · 1 375 · -15 % | — |
| w|6|74 | w6074 · G1 | 6 · rank | 6 (4–8) | ✗ | 49 · 1.03 · 32 | 990 · ∞ · 17 | 2 639 · 5.18 · 66 | 1 326 · 2.37 · 51 | 2.86 / 1.03 | 1 251 | 42 | 1 094 / 1 234 | 1 700 | 32.2 / **30.0 %** | 0 (0.00 %) · 0 | 21 / 0 / 0 | -394 · 0.80 · 1 396 · -1 % | — |
| w|6|75 | w6075 · G1 | 6 · rank | 6 (4–8) | ✗ | 186 · 1.13 · 31 | 823 · ∞ · 19 | 3 124 · 5.85 · 68 | 1 570 · 4.27 · 47 | 3.75 / 1.13 | 1 426 | 41 | 1 046 / 1 179 | 1 800 | 36.6 / **34.3 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -65 · 0.96 · 954 · -1 % | — |
| w|6|76 | w6076 · G1 | 6 · rank | 6 (4–8) | ✗ | 255 · 1.18 · 31 | 923 · ∞ · 18 | 2 915 · 4.28 · 68 | 858 · 1.90 · 45 | 2.46 / 1.18 | 1 238 | 40 | 1 243 / 1 252 | 1 900 | 28.2 / **28.1 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 178 · 1.15 · 1 004 · -1 % | — |
| w|6|77 | w6077 · G1 | 6 · rank | 6 (4–8) | ✗ | 80 · 1.06 · 30 | 1 096 · ∞ · 18 | 2 948 · 4.63 · 69 | 1 853 · 5.31 · 50 | 3.66 / 1.06 | 1 494 | 42 | 1 052 / 1 186 | 1 800 | 38.3 / **35.8 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -38 · 0.98 · 1 396 · -15 % | — |
| w|6|78 | w6078 · G1 | 6 · rank | 6 (4–8) | ✗ | 227 · 1.16 · 30 | 964 · ∞ · 19 | 2 568 · 3.65 · 70 | 856 · 1.92 · 40 | 2.25 / 1.16 | 1 154 | 40 | 1 132 / 1 147 | 1 800 | 28.4 / **28.2 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | -204 · 0.88 · 1 396 · -15 % | — |
| w|6|79 | w6079 · G1 | 6 · rank | 6 (4–8) | M | 419 · 1.29 · 32 | 1 108 · ∞ · 19 | 2 876 · 4.41 · 64 | 742 · 1.66 · 48 | 2.46 / 1.29 | 1 286 | 41 | 1 104 / 1 239 | 1 800 | 32.1 / **30.1 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | 635 · 1.76 · 933 · -22 % | — |
| w|6|80 | w6080 · G1 | 6 · rank | 6 (4–8) | M | 809 · 1.70 · 31 | 1 191 · ∞ · 19 | 3 109 · 13.65 · 61 | 1 293 · 2.95 · 47 | 6.10 / 1.70 | 1 600 | 40 | 843 / 978 | 1 800 | 45.9 / **42.6 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -427 · 0.73 · 1 181 · -17 % | — |
| w|6|81 | w6081 · G1 | 6 · rank | 6 (4–8) | M | 360 · 1.31 · 29 | 868 · ∞ · 17 | 3 255 · 5.98 · 71 | 1 291 · 2.78 · 46 | 3.35 / 1.31 | 1 443 | 41 | 797 / 806 | 1 800 | 42.5 / **42.3 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -145 · 0.92 · 1 128 · -1 % | — |
| w|6|82 | w6082 · G1 | 6 · rank | 6 (4–8) | M | 950 · 2.09 · 31 | 820 · ∞ · 16 | 3 375 · 6.69 · 69 | 1 574 · 3.91 · 48 | 4.23 / 2.09 | 1 680 | 41 | 763 / 899 | 1 800 | 50.5 / **46.7 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | -365 · 0.79 · 1 357 · -1 % | — |
| w|6|83 | w6083 · G1 | 6 · rank | 6 (4–8) | ✗ | 66 · 1.05 · 33 | 766 · ∞ · 15 | 2 898 · 5.14 · 74 | 974 · 1.93 · 48 | 2.71 / 1.05 | 1 176 | 42 | 1 167 / 1 302 | 1 800 | 28.5 / **26.7 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 156 · 1.11 · 1 181 · -17 % | — |
| w|6|84 | w6084 · G1 | 6 · rank | 6 (4–8) | M | 511 · 1.36 · 32 | 823 · ∞ · 17 | 3 002 · 10.36 · 64 | 1 650 · 3.66 · 52 | 5.12 / 1.36 | 1 497 | 41 | 1 083 / 1 218 | 1 800 | 37.7 / **35.3 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -498 · 0.71 · 1 375 · -15 % | — |
| w|6|85 | w6085 · G1 | 6 · rank | 6 (4–8) | ✗ | 96 · 1.08 · 29 | 1 161 · ∞ · 21 | 3 105 · 5.67 · 71 | 517 · 1.44 · 46 | 2.73 / 1.08 | 1 220 | 42 | 959 / 1 094 | 1 800 | 32.8 / **30.6 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | 209 · 1.15 · 1 128 · -1 % | — |
| w|6|86 | w6086 · G1 | 6 · rank | 6 (4–8) | M | 388 · 1.33 · 33 | 902 · ∞ · 17 | 3 393 · 8.21 · 70 | 1 421 · 2.97 · 50 | 4.17 / 1.33 | 1 526 | 42 | 840 / 975 | 1 800 | 43.8 / **40.7 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -241 · 0.85 · 1 201 · -1 % | — |
| w|6|87 | w6087 · G1 | 6 · rank | 6 (4–8) | M | 399 · 1.35 · 28 | 808 · ∞ · 16 | 3 113 · 5.33 · 71 | 1 940 · 5.65 · 52 | 4.11 / 1.35 | 1 565 | 42 | 843 / 976 | 1 800 | 44.9 / **41.7 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -442 · 0.75 · 1 396 · -15 % | — |
| w|6|88 | w6088 · G1 | 6 · rank | 6 (4–8) | ✗ | 275 · 1.19 · 34 | 1 039 · ∞ · 19 | 3 129 · 5.69 · 65 | 1 362 · 2.59 · 52 | 3.15 / 1.19 | 1 451 | 42 | 1 109 / 1 250 | 1 800 | 36.1 / **33.7 %** | 0 (0.00 %) · 0 | 23 / 0 / 0 | 374 · 1.33 · 940 · -22 % | — |
| w|6|89 | w6089 · G1 | 6 · rank | 6 (4–8) | M | 535 · 1.38 · 33 | 1 239 · ∞ · 20 | 2 944 · 4.15 · 75 | 712 · 1.57 · 48 | 2.37 / 1.38 | 1 358 | 44 | 1 038 / 1 172 | 1 900 | 34.2 / **32.0 %** | 0 (0.00 %) · 0 | 19 / 0 / 0 | 54 · 1.04 · 1 096 · -19 % | — |
| w|6|90 | w6090 · G1 | 6 · rank | 6 (4–8) | M | 559 · 1.39 · 35 | 1 147 · ∞ · 20 | 3 078 · 5.70 · 69 | 984 · 2.02 · 49 | 3.04 / 1.39 | 1 442 | 43 | 940 / 1 088 | 1 800 | 39.2 / **36.3 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -418 · 0.76 · 1 162 · -1 % | — |
| w|6|91 | w6091 · G1 | 6 · rank | 6 (4–8) | M | 495 · 1.35 · 34 | 1 247 · ∞ · 22 | 2 892 · 4.80 · 69 | 1 337 · 2.66 · 47 | 2.93 / 1.35 | 1 493 | 43 | 1 030 / 1 058 | 1 800 | 38.7 / **38.1 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | 153 · 1.13 · 1 376 · -15 % | — |
| w|6|92 | w6092 · G1 | 6 · rank | 6 (4–8) | ✗ | 96 · 1.07 · 31 | 1 020 · ∞ · 20 | 2 846 · 4.15 · 71 | 1 817 · 4.79 · 48 | 3.34 / 1.07 | 1 445 | 42 | 1 104 / 1 239 | 1 800 | 36.1 / **33.8 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -396 · 0.77 · 1 162 · -1 % | — |
| w|6|93 | w6093 · G1 | 6 · rank | 6 (4–8) | M | 994 · 2.15 · 30 | 1 072 · ∞ · 17 | 2 487 · 3.68 · 66 | 1 495 · 3.03 · 48 | 2.96 / 2.15 | 1 512 | 40 | 771 / 899 | 1 900 | 43.9 / **40.9 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | -131 · 0.91 · 1 114 · -1 % | — |
| w|6|94 | w6094 · G1 | 6 · rank | 6 (4–8) | ✗ | 91 · 1.06 · 28 | 970 · ∞ · 18 | 3 189 · 6.51 · 65 | 1 361 · 2.71 · 48 | 3.43 / 1.06 | 1 403 | 40 | 1 162 / 1 332 | 1 800 | 34.0 / **31.4 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | 216 · 1.18 · 848 · -1 % | — |
| w|6|95 | w6095 · G1 | 6 · rank | 6 (4–8) | M | 414 · 1.29 · 32 | 997 · ∞ · 20 | 3 456 · 6.54 · 74 | 1 304 · 2.63 · 48 | 3.49 / 1.29 | 1 542 | 44 | 1 066 / 1 075 | 1 800 | 39.2 / **39.1 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -6 · 1.00 · 1 115 · -1 % | — |
| w|6|96 | w6096 · G1 | 6 · rank | 6 (4–8) | ✗ | -3 · 1.00 · 32 | 1 098 · ∞ · 18 | 2 914 · 4.95 · 68 | 1 787 · 4.59 · 48 | 3.51 / 1.00 | 1 449 | 42 | 1 141 / 1 296 | 1 800 | 35.5 / **33.0 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -439 · 0.74 · 1 375 · -1 % | — |
| w|6|97 | w6097 · G1 | 6 · rank | 6 (4–8) | M | 299 · 1.21 · 33 | 1 043 · ∞ · 19 | 3 057 · 5.62 · 66 | 1 443 · 2.68 · 55 | 3.17 / 1.21 | 1 461 | 43 | 1 016 / 1 149 | 1 800 | 38.1 / **35.6 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 26 · 1.02 · 933 · -22 % | — |
| w|6|98 | w6098 · G1 | 6 · rank | 6 (4–8) | ✗ | 117 · 1.08 · 32 | 908 · ∞ · 16 | 2 770 · 4.76 · 70 | 602 · 1.48 · 50 | 2.44 / 1.08 | 1 099 | 42 | 1 028 / 1 167 | 1 800 | 28.5 / **26.6 %** | 0 (0.00 %) · 0 | 18 / 0 / 0 | -503 · 0.69 · 1 357 · -1 % | — |
| w|6|99 | w6099 · G1 | 6 · rank | 6 (4–8) | ✗ | -112 · 0.92 · 31 | 983 · ∞ · 21 | 2 855 · 5.17 · 64 | 1 313 · 3.27 · 42 | 3.12 / 0.92 | 1 260 | 40 | 1 075 / 1 214 | 1 800 | 31.9 / **29.8 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | -221 · 0.85 · 1 396 · -1 % | — |
| w|6|100 | w6100 · G1 | 6 · rank | 6 (4–8) | M | 701 · 1.60 · 31 | 873 · ∞ · 17 | 2 230 · 3.57 · 65 | 981 · 1.95 · 51 | 2.38 / 1.60 | 1 196 | 41 | 769 / 908 | 1 800 | 35.8 / **33.1 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -98 · 0.94 · 919 · -1 % | — |
| w|6|101 | w6101 · G1 | 6 · rank | 6 (4–8) | M | 739 · 1.85 · 31 | 1 113 · ∞ · 19 | 3 076 · 5.92 · 64 | 1 424 · 3.30 · 47 | 3.69 / 1.85 | 1 588 | 40 | 741 / 878 | 1 800 | 48.4 / **44.7 %** | 0 (0.00 %) · 0 | 37 / 0 / 0 | -266 · 0.85 · 1 201 · -1 % | — |
| w|6|102 | w6102 · G1 | 6 · rank | 6 (4–8) | M | 788 · 1.91 · 33 | 826 · ∞ · 16 | 2 945 · 5.34 · 70 | 1 671 · 3.68 · 50 | 3.64 / 1.91 | 1 558 | 42 | 819 / 947 | 1 800 | 45.3 / **42.2 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | -455 · 0.74 · 1 201 · -1 % | — |
| w|6|103 | w6103 · G1 | 6 · rank | 6 (4–8) | ✗ | -240 · 0.83 · 28 | 1 123 · ∞ · 18 | 3 566 · 7.89 · 68 | 1 191 · 2.14 · 50 | 3.62 / 0.83 | 1 410 | 41 | 1 243 / 1 272 | 1 800 | 32.9 / **32.5 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 55 · 1.04 · 867 · -1 % | — |
| w|6|104 | w6104 · G1 | 6 · rank | 6 (4–8) | ✗ | 181 · 1.13 · 33 | 908 · ∞ · 20 | 2 748 · 5.66 · 63 | 1 349 · 3.81 · 45 | 3.53 / 1.13 | 1 297 | 40 | 1 052 / 1 209 | 1 800 | 33.2 / **30.7 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | 276 · 1.27 · 654 · -1 % | — |
| w|6|105 | w6105 · G1 | 6 · rank | 6 (4–8) | M | 380 · 1.27 · 31 | 1 100 · ∞ · 18 | 2 975 · 5.31 · 71 | 1 447 · 2.90 · 49 | 3.16 / 1.27 | 1 476 | 42 | 1 052 / 1 059 | 1 800 | 37.8 / **37.7 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -279 · 0.81 · 1 128 · -1 % | — |
| w|6|106 | w6106 · G1 | 6 · rank | 6 (4–8) | M | 442 · 1.39 · 28 | 1 101 · ∞ · 19 | 3 058 · 7.66 · 69 | 1 900 · 5.61 · 46 | 4.88 / 1.39 | 1 625 | 40 | 1 033 / 1 035 | 1 800 | 42.0 / **42.0 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -69 · 0.96 · 1 181 · -1 % | — |
| w|6|107 | w6107 · G1 | 6 · rank | 6 (4–8) | ✗ | 91 · 1.06 · 30 | 934 · ∞ · 19 | 2 882 · 5.53 · 68 | 831 · 1.77 · 48 | 2.79 / 1.06 | 1 185 | 41 | 1 065 / 1 200 | 1 800 | 30.1 / **28.2 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | 340 · 1.31 · 933 · -22 % | — |
| w|6|108 | w6108 · G1 | 6 · rank | 6 (4–8) | M | 565 · 1.49 · 31 | 1 074 · ∞ · 18 | 3 114 · 4.70 · 72 | 1 481 · 3.25 · 50 | 3.15 / 1.49 | 1 559 | 43 | 1 040 / 1 168 | 1 800 | 40.2 / **37.7 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -414 · 0.76 · 1 375 · -1 % | — |
| w|6|109 | w6109 · G1 | 6 · rank | 6 (4–8) | M | 646 · 1.45 · 35 | 1 009 · ∞ · 17 | 3 032 · 7.53 · 70 | 1 448 · 3.55 · 45 | 4.18 / 1.45 | 1 534 | 42 | 1 162 / 1 310 | 1 800 | 37.2 / **34.7 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | -219 · 0.87 · 1 375 · -15 % | — |
| w|6|110 | w6110 · G1 | 6 · rank | 6 (4–8) | ✗ | 141 · 1.10 · 31 | 879 · ∞ · 20 | 2 918 · 3.96 · 76 | 1 077 · 2.31 · 48 | 2.46 / 1.10 | 1 254 | 44 | 1 029 / 1 044 | 1 800 | 32.5 / **32.2 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -64 · 0.96 · 1 181 · -1 % | — |
| w|6|111 | w6111 · G1 | 6 · rank | 6 (4–8) | M | 427 · 1.30 · 32 | 805 · ∞ · 14 | 3 179 · 5.52 · 73 | 1 275 · 2.65 · 49 | 3.16 / 1.30 | 1 421 | 42 | 950 / 1 085 | 1 800 | 38.4 / **35.8 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -165 · 0.90 · 1 128 · -1 % | — |
| w|6|112 | w6112 · G1 | 6 · rank | 6 (4–8) | M | 628 · 1.56 · 31 | 942 · ∞ · 17 | 3 332 · 7.16 · 72 | 1 741 · 6.57 · 46 | 5.10 / 1.56 | 1 661 | 42 | 1 097 / 1 224 | 1 800 | 41.6 / **39.1 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -638 · 0.67 · 1 396 · -1 % | — |
| w|6|113 | w6113 · G1 | 6 · rank | 6 (4–8) | M | 306 · 1.26 · 32 | 597 · ∞ · 12 | 2 975 · 5.58 · 67 | 1 319 · 2.62 · 47 | 3.15 / 1.26 | 1 300 | 40 | 737 / 877 | 1 800 | 39.7 / **36.6 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | -57 · 0.96 · 1 376 · -15 % | — |
| w|6|114 | w6114 · G1 | 6 · rank | 6 (4–8) | ✗ | 109 · 1.08 · 32 | 1 138 · ∞ · 19 | 3 336 · 10.02 · 68 | 1 288 · 2.33 · 50 | 4.48 / 1.08 | 1 468 | 42 | 1 108 / 1 118 | 1 800 | 36.5 / **36.4 %** | 0 (0.00 %) · 0 | 21 / 0 / 0 | 81 · 1.06 · 1 149 · -1 % | — |
| w|6|115 | w6115 · G1 | 6 · rank | 6 (4–8) | M | 511 · 1.46 · 31 | 810 · ∞ · 17 | 2 874 · 5.16 · 71 | 1 223 · 2.46 · 47 | 3.03 / 1.46 | 1 354 | 42 | 1 032 / 1 159 | 1 800 | 35.1 / **32.9 %** | 0 (0.00 %) · 0 | 37 / 0 / 0 | -380 · 0.76 · 1 181 · -1 % | — |
| w|6|116 | w6116 · G1 | 6 · rank | 6 (4–8) | M | 504 · 1.43 · 30 | 954 · ∞ · 15 | 2 959 · 5.43 · 68 | 1 431 · 3.14 · 48 | 3.33 / 1.43 | 1 462 | 40 | 789 / 798 | 1 800 | 43.3 / **43.1 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | 436 · 1.42 · 1 135 · -18 % | — |
| w|6|117 | w6117 · G1 | 6 · rank | 6 (4–8) | M | 875 · 1.76 · 30 | 890 · ∞ · 17 | 2 895 · 4.30 · 69 | 1 264 · 2.42 · 49 | 2.82 / 1.76 | 1 481 | 41 | 755 / 923 | 2 100 | 41.0 / **37.5 %** | 0 (0.00 %) · 0 | 23 / 0 / 0 | -341 · 0.81 · 1 181 · -1 % | — |
| w|6|118 | w6118 · G1 | 6 · rank | 6 (4–8) | M | 483 · 1.43 · 31 | 895 · ∞ · 16 | 2 943 · 5.53 · 65 | 1 080 · 2.17 · 49 | 3.04 / 1.43 | 1 350 | 40 | 835 / 968 | 1 800 | 38.9 / **36.1 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | -157 · 0.91 · 1 096 · -1 % | — |
| w|6|119 | w6119 · G1 | 6 · rank | 6 (4–8) | ✗ | 230 · 1.16 · 34 | 820 · ∞ · 17 | 3 262 · 8.59 · 69 | 1 363 · 2.75 · 48 | 4.17 / 1.16 | 1 419 | 42 | 1 048 / 1 077 | 1 800 | 36.4 / **35.9 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | -266 · 0.85 · 1 375 · -15 % | — |
| w|6|120 | w6120 · G1 | 6 · rank | 6 (4–8) | ✗ | 74 · 1.05 · 30 | 1 087 · ∞ · 18 | 3 058 · 5.99 · 66 | 712 · 1.73 · 43 | 2.92 / 1.05 | 1 233 | 39 | 1 038 / 1 196 | 1 900 | 31.0 / **28.7 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 85 · 1.05 · 1 201 · -1 % | — |
| w|6|121 | w6121 · G1 | 6 · rank | 6 (4–8) | M | 647 · 1.56 · 33 | 1 077 · ∞ · 19 | 2 552 · 3.60 · 70 | 794 · 1.83 · 44 | 2.33 / 1.56 | 1 267 | 42 | 840 / 975 | 1 800 | 36.4 / **33.8 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -168 · 0.89 · 1 396 · -1 % | — |
| w|6|122 | w6122 · G1 | 6 · rank | 6 (4–8) | M | 456 · 1.40 · 30 | 1 022 · ∞ · 15 | 2 484 · 3.86 · 65 | 1 376 · 3.05 · 46 | 2.77 / 1.40 | 1 335 | 39 | 1 019 / 1 146 | 1 800 | 34.8 / **32.6 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | -436 · 0.74 · 1 396 · -1 % | — |
| w|6|123 | w6123 · G1 | 6 · rank | 6 (4–8) | ✗ | 174 · 1.12 · 32 | 1 115 · ∞ · 18 | 3 219 · 7.87 · 67 | 1 944 · 4.96 · 50 | 4.65 / 1.12 | 1 613 | 42 | 1 015 / 1 152 | 1 800 | 42.1 / **39.3 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 659 · 1.66 · 933 · -1 % | — |
| w|6|124 | w6124 · G1 | 6 · rank | 6 (4–8) | ✗ | 82 · 1.06 · 31 | 949 · ∞ · 17 | 2 563 · 4.10 · 70 | 1 459 · 3.42 · 49 | 2.86 / 1.06 | 1 263 | 42 | 1 104 / 1 257 | 1 800 | 31.5 / **29.3 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -472 · 0.73 · 1 396 · -1 % | — |
| w|6|125 | w6125 · G1 | 6 · rank | 6 (4–8) | M | 327 · 1.28 · 30 | 1 037 · ∞ · 17 | 2 756 · 4.07 · 67 | 1 173 · 2.19 · 51 | 2.52 / 1.28 | 1 323 | 41 | 908 / 917 | 1 800 | 36.6 / **36.4 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | 84 · 1.06 · 919 · -22 % | — |
| w|6|126 | w6126 · G1 | 6 · rank | 6 (4–8) | M | 287 · 1.20 · 32 | 1 075 · ∞ · 19 | 3 235 · 5.65 · 71 | 1 494 · 3.29 · 47 | 3.38 / 1.20 | 1 523 | 42 | 1 024 / 1 205 | 2 100 | 36.7 / **33.8 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | -400 · 0.80 · 1 375 · -1 % | — |
| w|6|127 | w6127 · G1 | 6 · rank | 6 (4–8) | M | 882 · 2.01 · 32 | 668 · ∞ · 15 | 3 124 · 5.52 · 69 | 1 644 · 4.46 · 47 | 4.00 / 2.01 | 1 579 | 41 | 834 / 836 | 1 800 | 45.5 / **45.5 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 51 · 1.03 · 1 110 · -1 % | — |
| w|6|128 | w6128 · G1 | 6 · rank | 6 (4–8) | M | 487 · 1.42 · 31 | 1 248 · ∞ · 20 | 2 794 · 4.44 · 66 | 1 069 · 2.20 · 46 | 2.69 / 1.42 | 1 399 | 41 | 773 / 787 | 1 800 | 41.8 / **41.5 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 356 · 1.33 · 954 · -21 % | — |
| w|6|129 | w6129 · G1 | 6 · rank | 6 (4–8) | M | 400 · 1.35 · 28 | 1 022 · ∞ · 19 | 2 961 · 5.51 · 69 | 1 430 · 2.87 · 48 | 3.24 / 1.35 | 1 453 | 41 | 835 / 968 | 1 800 | 41.9 / **38.9 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | -1 · 1.00 · 1 181 · -17 % | — |
| w|6|130 | w6130 · G1 | 6 · rank | 6 (4–8) | M | 520 · 1.45 · 30 | 932 · ∞ · 18 | 3 408 · 6.86 · 70 | 1 067 · 2.44 · 47 | 3.58 / 1.45 | 1 482 | 41 | 880 / 1 015 | 1 600 | 44.1 / **40.8 %** | 0 (0.00 %) · 0 | 17 / 0 / 0 | -523 · 0.73 · 1 376 · -1 % | — |
| w|6|131 | w6131 · G1 | 6 · rank | 6 (4–8) | M | 539 · 1.47 · 30 | 1 167 · ∞ · 19 | 2 768 · 4.91 · 67 | 855 · 1.65 · 49 | 2.68 / 1.47 | 1 332 | 41 | 789 / 796 | 1 800 | 39.4 / **39.3 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | 417 · 1.34 · 1 128 · -1 % | — |
| w|6|132 | w6132 · G1 | 6 · rank | 6 (4–8) | M | 523 · 1.45 · 31 | 1 250 · ∞ · 19 | 2 907 · 5.27 · 69 | 1 475 · 3.30 · 50 | 3.34 / 1.45 | 1 539 | 42 | 689 / 824 | 1 800 | 48.4 / **44.6 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -376 · 0.78 · 1 110 · -1 % | — |
| w|6|133 | w6133 · G1 | 6 · rank | 6 (4–8) | ✗ | -24 · 0.98 · 30 | 924 · ∞ · 17 | 3 118 · 5.00 · 68 | 1 406 · 3.78 · 49 | 3.26 / 0.98 | 1 356 | 41 | 1 083 / 1 218 | 1 800 | 34.2 / **32.0 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -284 · 0.84 · 1 375 · -1 % | — |
| w|6|134 | w6134 · G1 | 6 · rank | 6 (4–8) | M | 660 · 1.58 · 29 | 1 022 · ∞ · 19 | 2 876 · 4.18 · 71 | 1 129 · 2.36 · 49 | 2.71 / 1.58 | 1 422 | 42 | 769 / 902 | 1 800 | 42.6 / **39.5 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | 338 · 1.27 · 1 149 · -18 % | — |
| w|6|135 | w6135 · G1 | 6 · rank | 6 (4–8) | M | 329 · 1.23 · 32 | 948 · ∞ · 19 | 3 437 · 10.50 · 69 | 677 · 1.59 · 45 | 4.44 / 1.23 | 1 348 | 41 | 1 094 / 1 229 | 1 800 | 33.8 / **31.7 %** | 0 (0.00 %) · 0 | 23 / 0 / 0 | -148 · 0.90 · 1 375 · -15 % | — |
| w|6|136 | w6136 · G1 | 6 · rank | 6 (4–8) | M | 553 · 1.49 · 32 | 863 · ∞ · 15 | 3 068 · 6.39 · 65 | 1 162 · 2.46 · 48 | 3.45 / 1.49 | 1 411 | 40 | 1 022 / 1 150 | 1 800 | 36.7 / **34.4 %** | 0 (0.00 %) · 0 | 34 / 0 / 0 | 23 · 1.01 · 933 · -1 % | — |
| w|6|137 | w6137 · G1 | 6 · rank | 6 (4–8) | M | 415 · 1.36 · 31 | 773 · ∞ · 15 | 2 506 · 4.69 · 67 | 1 005 · 1.86 · 50 | 2.64 / 1.36 | 1 175 | 41 | 1 055 / 1 056 | 1 800 | 30.0 / **30.0 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | 37 · 1.03 · 1 110 · -1 % | — |
| w|6|138 | w6138 · G1 | 6 · rank | 6 (4–8) | ✗ | 155 · 1.13 · 27 | 975 · ∞ · 15 | 3 544 · 14.92 · 67 | 847 · 1.76 · 49 | 5.94 / 1.13 | 1 380 | 40 | 843 / 978 | 1 800 | 39.6 / **36.7 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | -382 · 0.77 · 1 110 · -1 % | — |
| w|6|139 | w6139 · G1 | 6 · rank | 6 (4–8) | M | 650 · 1.56 · 30 | 924 · ∞ · 19 | 2 405 · 4.26 · 64 | 1 091 · 2.29 · 47 | 2.71 / 1.56 | 1 268 | 40 | 755 / 922 | 2 000 | 36.1 / **33.0 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 257 · 1.20 · 1 129 · -18 % | — |
| w|6|140 | w6140 · G1 | 6 · rank | 6 (4–8) | ✗ | 212 · 1.18 · 31 | 866 · ∞ · 19 | 3 525 · 9.32 · 66 | 727 · 1.76 · 45 | 4.09 / 1.18 | 1 333 | 40 | 1 032 / 1 159 | 1 800 | 34.5 / **32.4 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | 424 · 1.41 · 1 162 · -17 % | — |
| w|6|141 | w6141 · G1 | 6 · rank | 6 (4–8) | ✗ | 123 · 1.09 · 30 | 1 096 · ∞ · 20 | 2 319 · 4.27 · 61 | 1 278 · 2.67 · 48 | 2.68 / 1.09 | 1 204 | 40 | 1 104 / 1 257 | 1 800 | 30.0 / **27.9 %** | 0 (0.00 %) · 0 | 37 / 0 / 0 | -77 · 0.94 · 934 · -22 % | — |
| w|6|142 | w6142 · G1 | 6 · rank | 6 (4–8) | ✗ | 200 · 1.17 · 28 | 1 090 · ∞ · 19 | 3 632 · 10.50 · 73 | 960 · 1.82 · 51 | 4.50 / 1.17 | 1 470 | 43 | 843 / 978 | 1 700 | 43.4 / **40.2 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 372 · 1.36 · 901 · -1 % | — |
| w|6|143 | w6143 · G1 | 6 · rank | 6 (4–8) | M | 794 · 1.69 · 33 | 1 023 · ∞ · 18 | 3 282 · 6.47 · 71 | 1 313 · 2.72 · 48 | 3.63 / 1.69 | 1 603 | 42 | 769 / 902 | 1 800 | 48.0 / **44.5 %** | 0 (0.00 %) · 0 | 22 / 0 / 0 | 258 · 1.19 · 919 · -1 % | — |
| w|6|144 | w6144 · G1 | 6 · rank | 6 (4–8) | M | 494 · 1.43 · 31 | 673 · ∞ · 12 | 3 253 · 9.02 · 70 | 1 385 · 3.19 · 48 | 4.55 / 1.43 | 1 451 | 40 | 1 015 / 1 025 | 1 800 | 37.9 / **37.7 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 698 · 1.95 · 867 · -23 % | — |
| w|6|145 | w6145 · G1 | 6 · rank | 6 (4–8) | M | 427 · 1.30 · 34 | 1 138 · ∞ · 20 | 2 921 · 5.30 · 71 | 1 267 · 2.50 · 50 | 3.03 / 1.30 | 1 438 | 44 | 1 124 / 1 142 | 1 800 | 35.5 / **35.2 %** | 0 (0.00 %) · 0 | 23 / 0 / 0 | 160 · 1.12 · 954 · -1 % | — |
| w|6|146 | w6146 · G1 | 6 · rank | 6 (4–8) | ✗ | -85 · 0.94 · 30 | 984 · ∞ · 18 | 3 019 · 5.37 · 70 | 872 · 1.84 · 49 | 2.72 / 0.94 | 1 197 | 42 | 1 118 / 1 253 | 1 800 | 29.7 / **27.8 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -211 · 0.84 · 1 201 · -17 % | — |
| w|6|147 | w6147 · G1 | 6 · rank | 6 (4–8) | M | 775 · 1.67 · 32 | 873 · ∞ · 15 | 2 859 · 5.62 · 61 | 1 354 · 2.56 · 55 | 3.28 / 1.67 | 1 465 | 41 | 671 / 839 | 2 100 | 42.6 / **38.8 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 328 · 1.26 · 933 · -1 % | — |
| w|6|148 | w6148 · G1 | 6 · rank | 6 (4–8) | M | 315 · 1.22 · 33 | 1 126 · ∞ · 19 | 3 216 · 5.16 · 71 | 945 · 1.85 · 49 | 2.74 / 1.22 | 1 400 | 43 | 1 043 / 1 178 | 1 800 | 36.0 / **33.7 %** | 0 (0.00 %) · 0 | 23 / 0 / 0 | -257 · 0.84 · 1 357 · -1 % | — |
| w|6|149 | w6149 · G1 | 6 · rank | 6 (4–8) | ✗ | 248 · 1.17 · 32 | 1 118 · ∞ · 19 | 2 983 · 6.29 · 66 | 997 · 1.96 · 46 | 3.14 / 1.17 | 1 336 | 41 | 1 112 / 1 247 | 1 800 | 33.2 / **31.1 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -218 · 0.88 · 1 396 · -15 % | — |
| w|6|150 | w6150 · G1 | 6 · rank | 6 (4–8) | ✗ | 244 · 1.17 · 32 | 1 015 · ∞ · 14 | 3 068 · 4.29 · 75 | 1 416 · 2.84 · 48 | 2.77 / 1.17 | 1 436 | 42 | 1 029 / 1 038 | 1 800 | 37.2 / **37.0 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -101 · 0.92 · 1 201 · -1 % | — |
| w|6|151 | w6151 · G1 | 6 · rank | 6 (4–8) | ✗ | -91 · 0.94 · 30 | 905 · ∞ · 17 | 2 868 · 7.98 · 66 | 1 196 · 2.37 · 45 | 3.76 / 0.94 | 1 219 | 40 | 1 109 / 1 263 | 1 500 | 32.8 / **30.3 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | 312 · 1.37 · 919 · -22 % | — |
| w|6|152 | w6152 · G1 | 6 · rank | 6 (4–8) | M | 368 · 1.33 · 29 | 948 · ∞ · 19 | 2 766 · 5.38 · 64 | 1 127 · 2.43 · 44 | 3.05 / 1.33 | 1 302 | 39 | 1 097 / 1 233 | 1 800 | 32.6 / **30.5 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | -157 · 0.91 · 1 128 · -1 % | — |
| w|6|153 | w6153 · G1 | 6 · rank | 6 (4–8) | M | 407 · 1.35 · 31 | 816 · ∞ · 16 | 3 063 · 5.95 · 70 | 1 212 · 2.25 · 49 | 3.18 / 1.35 | 1 375 | 42 | 884 / 1 023 | 1 800 | 38.5 / **35.7 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -390 · 0.79 · 1 181 · -1 % | — |
| w|6|154 | w6154 · G1 | 6 · rank | 6 (4–8) | M | 360 · 1.25 · 34 | 846 · ∞ · 15 | 2 422 · 3.53 · 70 | 2 057 · 9.78 · 47 | 4.86 / 1.25 | 1 421 | 42 | 1 153 / 1 300 | 1 800 | 34.6 / **32.3 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | 114 · 1.09 · 933 · -22 % | — |
| w|6|155 | w6155 · G1 | 6 · rank | 6 (4–8) | M | 634 · 1.73 · 28 | 1 098 · ∞ · 20 | 2 752 · 7.15 · 66 | 1 110 · 2.21 · 50 | 3.70 / 1.73 | 1 399 | 41 | 777 / 788 | 1 800 | 41.7 / **41.4 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | 140 · 1.11 · 1 181 · -17 % | — |
| w|6|156 | w6156 · G1 | 6 · rank | 6 (4–8) | M | 548 · 1.62 · 28 | 1 134 · ∞ · 20 | 2 543 · 3.99 · 66 | 1 553 · 4.14 · 47 | 3.25 / 1.62 | 1 444 | 40 | 786 / 787 | 1 900 | 41.6 / **41.6 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 619 · 1.74 · 933 · -22 % | — |
| w|6|157 | w6157 · G1 | 6 · rank | 6 (4–8) | M | 547 · 1.48 · 31 | 924 · ∞ · 16 | 3 360 · 11.88 · 67 | 985 · 2.23 · 44 | 5.20 / 1.48 | 1 454 | 40 | 849 / 982 | 1 800 | 41.6 / **38.6 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -204 · 0.89 · 1 181 · -1 % | — |
| w|6|158 | w6158 · G1 | 6 · rank | 6 (4–8) | ✗ | 87 · 1.08 · 27 | 1 015 · ∞ · 20 | 2 914 · 5.34 · 70 | 1 311 · 2.87 · 48 | 3.09 / 1.08 | 1 332 | 41 | 849 / 982 | 1 800 | 38.1 / **35.4 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -196 · 0.88 · 1 110 · -1 % | — |
| w|6|159 | w6159 · G1 | 6 · rank | 6 (4–8) | ✗ | 94 · 1.07 · 31 | 1 129 · ∞ · 16 | 2 549 · 3.71 · 71 | 743 · 1.59 · 48 | 2.12 / 1.07 | 1 129 | 42 | 958 / 1 116 | 1 800 | 30.4 / **28.0 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | 55 · 1.04 · 1 096 · -19 % | — |
| w|6|160 | w6160 · G1 | 6 · rank | 6 (4–8) | ✗ | 238 · 1.17 · 33 | 1 079 · ∞ · 21 | 3 301 · 6.43 · 71 | 1 438 · 2.85 · 50 | 3.48 / 1.17 | 1 514 | 44 | 1 104 / 1 239 | 1 800 | 37.8 / **35.4 %** | 0 (0.00 %) · 0 | 36 / 0 / 0 | -266 · 0.82 · 1 396 · -1 % | — |
| w|6|161 | w6161 · G1 | 6 · rank | 6 (4–8) | M | 570 · 1.50 · 29 | 914 · ∞ · 17 | 3 057 · 5.31 · 66 | 799 · 1.77 · 46 | 2.86 / 1.50 | 1 335 | 40 | 1 033 / 1 043 | 1 800 | 34.5 / **34.3 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | 586 · 1.71 · 672 · -30 % | — |
| w|6|162 | w6162 · G1 | 6 · rank | 6 (4–8) | ✗ | 273 · 1.19 · 33 | 1 073 · ∞ · 20 | 2 494 · 3.68 · 65 | 1 223 · 2.45 · 50 | 2.44 / 1.19 | 1 266 | 42 | 1 094 / 1 249 | 1 800 | 31.7 / **29.4 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 96 · 1.07 · 1 128 · -18 % | — |
| w|6|163 | w6163 · G1 | 6 · rank | 6 (4–8) | ✗ | 197 · 1.17 · 30 | 1 010 · ∞ · 22 | 2 495 · 3.80 · 66 | 1 194 · 2.21 · 48 | 2.39 / 1.17 | 1 224 | 42 | 1 022 / 1 150 | 1 800 | 31.8 / **29.9 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | 288 · 1.24 · 915 · -1 % | — |
| w|6|164 | w6164 · G1 | 6 · rank | 6 (4–8) | ✗ | 166 · 1.12 · 31 | 1 017 · ∞ · 17 | 2 428 · 3.58 · 67 | 1 425 · 3.56 · 48 | 2.75 / 1.12 | 1 259 | 41 | 1 073 / 1 231 | 1 800 | 31.9 / **29.5 %** | 0 (0.00 %) · 0 | 20 / 0 / 0 | -404 · 0.77 · 1 375 · -1 % | — |
| w|6|165 | w6165 · G1 | 6 · rank | 6 (4–8) | M | 1 015 · 1.88 · 34 | 948 · ∞ · 15 | 2 637 · 4.82 · 65 | 1 315 · 2.78 · 49 | 3.16 / 1.88 | 1 479 | 41 | 944 / 1 072 | 2 000 | 38.0 / **35.7 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -576 · 0.71 · 1 396 · -1 % | — |
| w|6|166 | w6166 · G1 | 6 · rank | 6 (4–8) | M | 559 · 1.49 · 31 | 1 047 · ∞ · 18 | 2 691 · 3.90 · 68 | 1 708 · 4.48 · 46 | 3.29 / 1.49 | 1 501 | 41 | 755 / 890 | 1 800 | 45.3 / **41.9 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | 399 · 1.32 · 1 162 · -17 % | — |
| w|6|167 | w6167 · G1 | 6 · rank | 6 (4–8) | ✗ | -115 · 0.92 · 29 | 1 066 · ∞ · 20 | 3 026 · 5.71 · 70 | 1 255 · 2.68 · 50 | 3.10 / 0.92 | 1 308 | 42 | 1 104 / 1 237 | 1 800 | 32.6 / **30.6 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | -569 · 0.71 · 1 375 · -1 % | — |
| w|6|168 | w6168 · G1 | 6 · rank | 6 (4–8) | M | 534 · 1.47 · 31 | 846 · ∞ · 16 | 2 943 · 5.09 · 68 | 1 505 · 3.41 · 51 | 3.32 / 1.47 | 1 457 | 42 | 1 031 / 1 158 | 1 800 | 37.7 / **35.4 %** | 0 (0.00 %) · 0 | 34 / 0 / 0 | 80 · 1.06 · 919 · -22 % | — |
| w|6|169 | w6169 · G1 | 6 · rank | 6 (4–8) | M | 380 · 1.27 · 33 | 1 152 · ∞ · 18 | 3 427 · 9.10 · 71 | 1 075 · 2.11 · 45 | 4.16 / 1.27 | 1 509 | 42 | 950 / 1 138 | 1 900 | 39.7 / **36.1 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | 241 · 1.18 · 954 · -1 % | — |
| w|6|170 | w6170 · G1 | 6 · rank | 6 (4–8) | ✗ | 76 · 1.05 · 33 | 1 024 · ∞ · 17 | 3 202 · 9.38 · 73 | 1 133 · 2.23 · 51 | 4.22 / 1.05 | 1 359 | 44 | 1 100 / 1 253 | 1 600 | 35.8 / **33.1 %** | 0 (0.00 %) · 0 | 25 / 0 / 0 | -39 · 0.97 · 1 375 · -15 % | — |
| w|6|171 | w6171 · G1 | 6 · rank | 6 (4–8) | M | 816 · 1.93 · 31 | 1 037 · ∞ · 18 | 2 933 · 7.08 · 66 | 1 312 · 2.72 · 48 | 3.91 / 1.93 | 1 525 | 41 | 763 / 891 | 1 800 | 45.8 / **42.6 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | 394 · 1.38 · 934 · -22 % | — |
| w|6|172 | w6172 · G1 | 6 · rank | 6 (4–8) | ✗ | 155 · 1.11 · 32 | 1 054 · ∞ · 19 | 3 218 · 5.10 · 73 | 1 138 · 2.25 · 46 | 2.82 / 1.11 | 1 391 | 42 | 1 227 / 1 362 | 1 800 | 32.7 / **30.8 %** | 0 (0.00 %) · 0 | 19 / 0 / 0 | -20 · 0.99 · 1 375 · -1 % | — |
| w|6|173 | w6173 · G1 | 6 · rank | 6 (4–8) | M | 660 · 1.76 · 30 | 965 · ∞ · 19 | 2 981 · 5.35 · 67 | 1 602 · 3.66 · 48 | 3.59 / 1.76 | 1 552 | 41 | 674 / 801 | 1 800 | 49.3 / **45.6 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -157 · 0.89 · 1 375 · -1 % | — |
| w|6|174 | w6174 · G1 | 6 · rank | 6 (4–8) | M | 449 · 1.39 · 30 | 835 · ∞ · 15 | 2 395 · 3.60 · 65 | 1 132 · 2.31 · 48 | 2.44 / 1.39 | 1 203 | 40 | 1 032 / 1 159 | 1 800 | 31.1 / **29.2 %** | 0 (0.00 %) · 0 | 20 / 0 / 0 | -213 · 0.86 · 954 · -1 % | — |
| w|6|175 | w6175 · G1 | 6 · rank | 6 (4–8) | M | 422 · 1.37 · 29 | 1 193 · ∞ · 22 | 2 774 · 4.38 · 65 | 1 487 · 2.76 · 52 | 2.84 / 1.37 | 1 469 | 42 | 944 / 1 072 | 1 800 | 39.8 / **37.3 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | -158 · 0.88 · 1 201 · -1 % | — |
| w|6|176 | w6176 · G1 | 6 · rank | 6 (4–8) | ✗ | 132 · 1.09 · 31 | 951 · ∞ · 17 | 3 276 · 6.85 · 71 | 867 · 1.70 · 51 | 3.21 / 1.09 | 1 307 | 42 | 1 132 / 1 146 | 1 800 | 32.1 / **31.9 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -353 · 0.80 · 1 128 · -1 % | — |
| w|6|177 | w6177 · G1 | 6 · rank | 6 (4–8) | M | 388 · 1.34 · 31 | 903 · ∞ · 17 | 3 086 · 8.51 · 64 | 811 · 1.78 · 47 | 3.88 / 1.34 | 1 297 | 40 | 689 / 824 | 1 800 | 40.8 / **37.6 %** | 0 (0.00 %) · 0 | 40 / 0 / 0 | 114 · 1.10 · 1 110 · -1 % | — |
| w|6|178 | w6178 · G1 | 6 · rank | 6 (4–8) | M | 440 · 1.38 · 30 | 1 051 · ∞ · 19 | 3 341 · 5.97 · 77 | 1 010 · 2.17 · 49 | 3.17 / 1.38 | 1 460 | 44 | 1 010 / 1 146 | 1 800 | 38.2 / **35.7 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | 125 · 1.11 · 1 128 · -1 % | — |
| w|6|179 | w6179 · G1 | 6 · rank | 6 (4–8) | M | 560 · 1.49 · 32 | 958 · ∞ · 17 | 3 118 · 8.83 · 64 | 1 383 · 3.46 · 47 | 4.59 / 1.49 | 1 505 | 40 | 840 / 976 | 1 800 | 43.2 / **40.1 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | -52 · 0.97 · 867 · -1 % | — |
| w|6|180 | w6180 · G1 | 6 · rank | 6 (4–8) | M | 349 · 1.24 · 34 | 838 · ∞ · 16 | 2 926 · 5.92 · 63 | 1 653 · 4.37 · 47 | 3.84 / 1.24 | 1 441 | 40 | 1 036 / 1 189 | 1 800 | 37.2 / **34.5 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | 193 · 1.18 · 954 · -21 % | — |
| w|6|181 | w6181 · G1 | 6 · rank | 6 (4–8) | ✗ | 256 · 1.18 · 34 | 919 · ∞ · 19 | 3 197 · 7.95 · 67 | 1 403 · 3.22 · 46 | 4.12 / 1.18 | 1 444 | 42 | 1 104 / 1 239 | 1 800 | 36.0 / **33.8 %** | 0 (0.00 %) · 0 | 35 / 0 / 0 | -322 · 0.81 · 1 255 · -1 % | — |
| w|6|182 | w6182 · G1 | 6 · rank | 6 (4–8) | M | 412 · 1.35 · 30 | 916 · ∞ · 17 | 3 996 · 12.99 · 76 | 1 654 · 4.01 · 46 | 6.12 / 1.35 | 1 745 | 42 | 755 / 910 | 1 800 | 52.7 / **48.2 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -309 · 0.82 · 1 134 · -1 % | — |
| w|6|183 | w6183 · G1 | 6 · rank | 6 (4–8) | ✗ | 109 · 1.08 · 30 | 858 · ∞ · 17 | 3 178 · 5.60 · 74 | 1 212 · 2.63 · 46 | 3.10 / 1.08 | 1 339 | 42 | 1 034 / 1 167 | 1 800 | 34.6 / **32.4 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 315 · 1.24 · 1 181 · -1 % | — |
| w|6|184 | w6184 · G1 | 6 · rank | 6 (4–8) | M | 368 · 1.26 · 35 | 963 · ∞ · 15 | 3 186 · 8.94 · 67 | 991 · 2.37 · 45 | 4.19 / 1.26 | 1 377 | 40 | 1 028 / 1 169 | 1 800 | 35.7 / **33.3 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -66 · 0.96 · 1 181 · -1 % | — |
| w|6|185 | w6185 · G1 | 6 · rank | 6 (4–8) | M | 437 · 1.50 · 29 | 1 105 · ∞ · 22 | 2 631 · 4.66 · 63 | 1 597 · 4.33 · 47 | 3.50 / 1.50 | 1 443 | 40 | 753 / 881 | 1 800 | 43.6 / **40.5 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -361 · 0.77 · 919 · -1 % | — |
| w|6|186 | w6186 · G1 | 6 · rank | 6 (4–8) | M | 872 · 2.00 · 33 | 623 · ∞ · 14 | 2 942 · 5.09 · 71 | 1 369 · 2.88 · 48 | 3.32 / 2.00 | 1 452 | 42 | 753 / 881 | 1 800 | 43.9 / **40.7 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -48 · 0.97 · 1 375 · -15 % | — |
| w|6|187 | w6187 · G1 | 6 · rank | 6 (4–8) | ✗ | 124 · 1.09 · 30 | 1 154 · ∞ · 20 | 3 176 · 5.76 · 67 | 627 · 1.54 · 43 | 2.79 / 1.09 | 1 270 | 40 | 1 083 / 1 218 | 1 800 | 32.0 / **30.0 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | -121 · 0.93 · 1 376 · -1 % | — |
| w|6|188 | w6188 · G1 | 6 · rank | 6 (4–8) | M | 525 · 1.46 · 30 | 961 · ∞ · 18 | 3 370 · 6.49 · 72 | 1 158 · 2.22 · 49 | 3.39 / 1.46 | 1 503 | 42 | 777 / 910 | 1 800 | 44.8 / **41.5 %** | 0 (0.00 %) · 0 | 29 / 0 / 0 | 9 · 1.01 · 1 129 · -1 % | — |
| w|6|189 | w6189 · G1 | 6 · rank | 6 (4–8) | M | 339 · 1.29 · 31 | 985 · ∞ · 19 | 2 619 · 3.90 · 69 | 872 · 1.95 · 43 | 2.38 / 1.29 | 1 204 | 40 | 1 040 / 1 168 | 1 800 | 31.0 / **29.1 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | -264 · 0.83 · 940 · -1 % | — |
| w|6|190 | w6190 · G1 | 6 · rank | 6 (4–8) | M | 313 · 1.22 · 33 | 847 · ∞ · 19 | 2 865 · 5.22 · 68 | 1 513 · 4.10 · 45 | 3.51 / 1.22 | 1 384 | 41 | 1 102 / 1 244 | 1 900 | 33.7 / **31.5 %** | 0 (0.00 %) · 0 | 28 / 0 / 0 | 214 · 1.19 · 933 · -22 % | — |
| w|6|191 | w6191 · G1 | 6 · rank | 6 (4–8) | M | 415 · 1.36 · 29 | 971 · ∞ · 15 | 2 887 · 5.87 · 65 | 1 194 · 2.20 · 48 | 3.14 / 1.36 | 1 367 | 39 | 760 / 774 | 1 800 | 41.2 / **40.8 %** | 0 (0.00 %) · 0 | 24 / 0 / 0 | 625 · 1.81 · 933 · -22 % | — |
| w|6|192 | w6192 · G1 | 6 · rank | 6 (4–8) | ✗ | 205 · 1.14 · 32 | 1 038 · ∞ · 20 | 3 177 · 5.64 · 69 | 890 · 1.85 · 47 | 2.88 / 1.14 | 1 327 | 42 | 1 100 / 1 235 | 1 800 | 33.2 / **31.1 %** | 0 (0.00 %) · 0 | 33 / 0 / 0 | -90 · 0.94 · 1 129 · -18 % | — |
| w|6|193 | w6193 · G1 | 6 · rank | 6 (4–8) | M | 512 · 1.44 · 32 | 976 · ∞ · 19 | 3 095 · 5.73 · 66 | 1 596 · 3.58 · 49 | 3.58 / 1.44 | 1 545 | 42 | 854 / 886 | 1 900 | 42.8 / **42.1 %** | 0 (0.00 %) · 0 | 21 / 0 / 0 | -4 · 1.00 · 920 · -1 % | — |
| w|6|194 | w6194 · G1 | 6 · rank | 6 (4–8) | M | 313 · 1.27 · 29 | 1 095 · ∞ · 17 | 3 487 · 11.80 · 67 | 1 052 · 2.30 · 47 | 5.12 / 1.27 | 1 487 | 40 | 902 / 1 046 | 2 000 | 39.1 / **36.3 %** | 0 (0.00 %) · 0 | 26 / 0 / 0 | -195 · 0.87 · 1 375 · -15 % | — |
| w|6|195 | w6195 · G1 | 6 · rank | 6 (4–8) | ✗ | 61 · 1.04 · 33 | 988 · ∞ · 14 | 2 778 · 5.62 · 63 | 1 376 · 2.91 · 49 | 3.19 / 1.04 | 1 301 | 40 | 1 219 / 1 372 | 1 800 | 30.7 / **28.6 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | -133 · 0.89 · 1 114 · -1 % | — |
| w|6|196 | w6196 · G1 | 6 · rank | 6 (4–8) | ✗ | 229 · 1.16 · 33 | 1 162 · ∞ · 22 | 3 280 · 8.42 · 68 | 1 591 · 4.70 · 46 | 4.76 / 1.16 | 1 565 | 42 | 1 015 / 1 154 | 1 800 | 40.9 / **38.1 %** | 0 (0.00 %) · 0 | 30 / 0 / 0 | -363 · 0.81 · 1 375 · -1 % | — |
| w|6|197 | w6197 · G1 | 6 · rank | 6 (4–8) | ✗ | 223 · 1.16 · 32 | 912 · ∞ · 17 | 3 215 · 8.79 · 66 | 936 · 2.11 · 48 | 4.02 / 1.16 | 1 321 | 41 | 1 024 / 1 159 | 1 800 | 34.3 / **32.1 %** | 0 (0.00 %) · 0 | 22 / 0 / 0 | -485 · 0.73 · 1 181 · -1 % | — |
| w|6|198 | w6198 · G1 | 6 · rank | 6 (4–8) | M | 534 · 1.38 · 33 | 889 · ∞ · 19 | 3 087 · 5.44 · 65 | 736 · 1.82 · 44 | 2.88 / 1.38 | 1 311 | 40 | 1 104 / 1 237 | 1 800 | 32.7 / **30.7 %** | 0 (0.00 %) · 0 | 31 / 0 / 0 | 203 · 1.19 · 933 · -22 % | — |
| w|6|199 | w6199 · G1 | 6 · rank | 6 (4–8) | M | 396 · 1.34 · 29 | 887 · ∞ · 19 | 2 536 · 3.77 · 71 | 970 · 1.92 · 50 | 2.34 / 1.34 | 1 197 | 42 | 747 / 901 | 1 800 | 36.3 / **33.2 %** | 0 (0.00 %) · 0 | 27 / 0 / 0 | -122 · 0.93 · 1 375 · -1 % | — |
| w|6|999 | w6999 · G1 | 6 · rank | 6 (4–8) | M | 567 · 1.40 · 34 | 1 366 · ∞ · 25 | 3 100 · 4.24 · 78 | 1 446 · 2.29 · 61 | 2.64 / 1.40 | 1 620 | 50 | 1 016 / 1 151 | 1 800 | 42.3 / **39.5 %** | 0 (0.00 %) · 0 | 54 / 0 / 0 | 432 · 1.31 · 919 · -22 % | — |
| w|7|999 | w7999 · G1 | 6 · rank | 6 (4–8) | M | 508 · 1.59 · 25 | 425 · ∞ · 8 | 2 392 · 4.60 · 52 | 538 · 1.64 · 37 | 2.61 / 1.59 | 966 | 30 | 842 / 1 000 | 1 800 | 27.7 / **25.4 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | 160 · 1.21 · 613 · -23 % | — |
| w|8|999 | w8999 · G1 | 6 · rank | 5 (3–7) | ✗ | 68 · 1.11 · 17 | 224 · ∞ · 5 | 2 044 · 7.03 · 38 | 171 · 1.34 · 20 | 3.16 / 1.11 | 627 | 20 | 602 / 792 | 1 800 | 20.9 / **18.5 %** | 0 (0.00 %) · 0 | 32 / 0 / 0 | 41 · 1.14 · 428 · -32 % | — |
| w|9|0 | w9000 · G1 | 4 · rank | 6 (3–8) | ✗ | -4 · 0.99 · 33 | 612 · ∞ · 19 | 1 693 · 3.96 · 64 | 487 · 1.61 · 47 | 2.19 / 0.99 | 697 | 41 | 501 / 563 | 800 | 38.7 / **36.2 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -122 · 0.88 · 827 · -25 % | — |
| w|9|1 | w9001 · G1 | 4 · rank | 6 (3–8) | ✗ | 121 · 1.18 · 32 | 763 · ∞ · 21 | 1 835 · 4.34 · 69 | 643 · 2.02 · 45 | 2.51 / 1.18 | 841 | 42 | 400 / 461 | 800 | 52.5 / **48.8 %** | 0 (0.00 %) · 0 | 39 / 0 / 0 | -181 · 0.82 · 726 · -10 % | — |
| w|9|2 | w9002 · G1 | 4 · rank | 6 (3–8) | ✗ | -72 · 0.91 · 32 | 585 · ∞ · 18 | 1 628 · 6.63 · 57 | 627 · 2.11 · 42 | 3.22 / 0.91 | 692 | 37 | 531 / 579 | 800 | 37.2 / **35.4 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | 41 · 1.04 · 827 · -25 % | — |
| w|9|3 | w9003 · G1 | 4 · rank | 6 (3–8) | M | 404 · 1.80 · 32 | 431 · ∞ · 15 | 1 810 · 14.50 · 56 | 580 · 1.84 · 46 | 6.04 / 1.80 | 806 | 37 | 312 / 389 | 800 | 56.6 / **51.1 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | 235 · 1.27 · 573 · -35 % | — |
| w|9|4 | w9004 · G1 | 4 · rank | 6 (3–8) | M | 437 · 1.68 · 33 | 659 · ∞ · 17 | 1 985 · 15.11 · 60 | 547 · 1.98 · 40 | 6.25 / 1.68 | 907 | 38 | 465 / 549 | 800 | 52.4 / **47.8 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | 172 · 1.23 · 555 · -37 % | — |
| w|9|5 | w9005 · G1 | 4 · rank | 6 (3–8) | M | 240 · 1.30 · 34 | 442 · ∞ · 14 | 1 996 · 7.72 · 64 | 839 · 3.38 · 41 | 4.13 / 1.30 | 879 | 38 | 472 / 493 | 800 | 50.4 / **49.2 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | 44 · 1.05 · 555 · -13 % | — |
| w|9|6 | w9006 · G1 | 4 · rank | 6 (3–8) | M | 316 · 1.49 · 32 | 504 · ∞ · 16 | 1 724 · 4.85 · 62 | 679 · 2.01 · 48 | 2.78 / 1.49 | 806 | 40 | 492 / 545 | 800 | 45.2 / **42.6 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | 193 · 1.23 · 692 · -29 % | — |
| w|9|7 | w9007 · G1 | 4 · rank | 6 (3–8) | ✗ | 88 · 1.11 · 30 | 420 · ∞ · 14 | 1 620 · 4.92 · 62 | 701 · 2.13 · 46 | 2.72 / 1.11 | 707 | 38 | 528 / 549 | 800 | 38.1 / **37.2 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -51 · 0.95 · 555 · -13 % | — |
| w|9|8 | w9008 · G1 | 4 · rank | 6 (3–8) | M | 229 · 1.36 · 31 | 586 · ∞ · 15 | 1 697 · 4.96 · 63 | 815 · 2.86 · 44 | 3.06 / 1.36 | 832 | 38 | 356 / 419 | 800 | 55.0 / **50.8 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | -91 · 0.92 · 827 · -9 % | — |
| w|9|9 | w9009 · G1 | 4 · rank | 6 (3–8) | ✗ | -1 · 1.00 · 33 | 567 · ∞ · 17 | 1 567 · 4.01 · 62 | 807 · 2.80 · 43 | 2.60 / 1.00 | 735 | 39 | 545 / 606 | 800 | 38.9 / **36.5 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | 346 · 1.51 · 546 · -37 % | — |
| w|9|10 | w9010 · G1 | 4 · rank | 6 (3–8) | M | 315 · 1.48 · 33 | 685 · ∞ · 19 | 1 689 · 5.35 · 63 | 642 · 2.00 · 45 | 2.94 / 1.48 | 833 | 40 | 329 / 404 | 800 | 57.1 / **51.8 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 311 · 1.45 · 555 · -37 % | — |
| w|9|11 | w9011 · G1 | 4 · rank | 6 (3–8) | M | 143 · 1.22 · 31 | 623 · ∞ · 18 | 1 766 · 5.25 · 63 | 466 · 1.60 · 49 | 2.69 / 1.22 | 749 | 40 | 407 / 468 | 800 | 46.4 / **43.2 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | 26 · 1.03 · 726 · -28 % | — |
| w|9|12 | w9012 · G1 | 4 · rank | 6 (3–8) | M | 160 · 1.25 · 32 | 448 · ∞ · 14 | 1 755 · 5.46 · 63 | 601 · 1.93 · 45 | 2.88 / 1.25 | 741 | 38 | 385 / 460 | 800 | 47.2 / **43.1 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 129 · 1.13 · 546 · -14 % | — |
| w|9|13 | w9013 · G1 | 4 · rank | 6 (3–8) | M | 269 · 1.41 · 33 | 649 · ∞ · 19 | 1 358 · 3.24 · 61 | 716 · 2.09 · 46 | 2.25 / 1.41 | 748 | 40 | 404 / 424 | 800 | 46.5 / **45.4 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | -136 · 0.88 · 827 · -9 % | — |
| w|9|14 | w9014 · G1 | 4 · rank | 6 (3–8) | M | 261 · 1.38 · 34 | 660 · ∞ · 18 | 1 768 · 7.73 · 59 | 637 · 2.00 · 45 | 3.71 / 1.38 | 831 | 39 | 465 / 556 | 800 | 48.1 / **43.5 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | 315 · 1.39 · 827 · -25 % | — |
| w|9|15 | w9015 · G1 | 4 · rank | 6 (3–8) | ✗ | 100 · 1.12 · 34 | 577 · ∞ · 17 | 1 863 · 7.55 · 61 | 650 · 2.03 · 45 | 3.57 / 1.12 | 797 | 39 | 486 / 577 | 800 | 45.0 / **40.8 %** | 0 (0.00 %) · 0 | 39 / 0 / 0 | 386 · 1.55 · 555 · -37 % | — |
| w|9|16 | w9016 · G1 | 4 · rank | 6 (3–8) | M | 273 · 1.41 · 34 | 548 · ∞ · 15 | 2 014 · 21.34 · 58 | 569 · 1.86 · 46 | 8.20 / 1.41 | 851 | 38 | 465 / 549 | 800 | 49.2 / **44.9 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 294 · 1.43 · 555 · -37 % | — |
| w|9|17 | w9017 · G1 | 4 · rank | 6 (3–8) | M | 174 · 1.22 · 35 | 542 · ∞ · 17 | 1 633 · 4.91 · 62 | 472 · 1.61 · 46 | 2.58 / 1.22 | 705 | 40 | 486 / 563 | 800 | 39.8 / **36.6 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -240 · 0.79 · 827 · -9 % | — |
| w|9|18 | w9018 · G1 | 4 · rank | 6 (3–8) | ✗ | 62 · 1.08 · 32 | 600 · ∞ · 17 | 1 689 · 6.50 · 62 | 443 · 1.62 · 42 | 3.06 / 1.08 | 698 | 38 | 507 / 528 | 800 | 38.5 / **37.6 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | -99 · 0.92 · 693 · -11 % | — |
| w|9|19 | w9019 · G1 | 4 · rank | 6 (3–8) | ✗ | 23 · 1.03 · 30 | 579 · ∞ · 18 | 1 788 · 8.82 · 56 | 520 · 1.67 · 47 | 3.84 / 1.03 | 727 | 38 | 460 / 480 | 800 | 42.3 / **41.3 %** | 0 (0.00 %) · 0 | 36 / 0 / 0 | -94 · 0.92 · 705 · -11 % | — |
| w|9|20 | w9020 · G1 | 4 · rank | 6 (3–8) | M | 194 · 1.24 · 36 | 616 · ∞ · 18 | 1 686 · 5.51 · 59 | 801 · 2.24 · 51 | 3.00 / 1.24 | 824 | 41 | 489 / 550 | 800 | 46.4 / **43.4 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | 176 · 1.24 · 434 · -47 % | — |
| w|9|21 | w9021 · G1 | 4 · rank | 6 (3–8) | M | 241 · 1.30 · 35 | 412 · ∞ · 14 | 1 995 · 14.16 · 58 | 725 · 2.46 · 41 | 5.97 / 1.30 | 843 | 37 | 472 / 493 | 800 | 48.4 / **47.2 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | 48 · 1.05 · 555 · -13 % | — |
| w|9|22 | w9022 · G1 | 4 · rank | 6 (3–8) | ✗ | 90 · 1.11 · 33 | 529 · ∞ · 17 | 1 988 · 8.12 · 66 | 673 · 2.20 · 44 | 3.81 / 1.11 | 820 | 40 | 472 / 484 | 800 | 47.0 / **46.4 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | 297 · 1.37 · 737 · -10 % | — |
| w|9|23 | w9023 · G1 | 4 · rank | 6 (3–8) | M | 229 · 1.35 · 32 | 574 · ∞ · 15 | 1 753 · 4.81 · 67 | 966 · 3.35 · 43 | 3.17 / 1.35 | 880 | 39 | 383 / 444 | 800 | 56.2 / **52.2 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | -146 · 0.87 · 706 · -10 % | — |
| w|9|24 | w9024 · G1 | 4 · rank | 6 (3–8) | M | 278 · 1.44 · 31 | 703 · ∞ · 18 | 1 329 · 3.12 · 65 | 777 · 2.55 · 46 | 2.37 / 1.44 | 772 | 40 | 329 / 404 | 800 | 52.9 / **48.0 %** | 0 (0.00 %) · 0 | 40 / 0 / 0 | -81 · 0.92 · 839 · -24 % | — |
| w|9|25 | w9025 · G1 | 4 · rank | 6 (3–8) | ✗ | 98 · 1.12 · 32 | 567 · ∞ · 16 | 1 627 · 4.06 · 62 | 861 · 2.67 · 46 | 2.62 / 1.12 | 788 | 39 | 472 / 493 | 800 | 45.2 / **44.1 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 331 · 1.40 · 555 · -37 % | — |
| w|9|26 | w9026 · G1 | 4 · rank | 6 (3–8) | ✗ | 145 · 1.18 · 34 | 755 · ∞ · 21 | 1 815 · 5.60 · 64 | 711 · 2.38 · 42 | 3.05 / 1.18 | 857 | 40 | 503 / 564 | 800 | 47.4 / **44.4 %** | 0 (0.00 %) · 0 | 51 / 0 / 0 | 244 · 1.28 · 693 · -29 % | — |
| w|9|27 | w9027 · G1 | 4 · rank | 6 (3–8) | M | 162 · 1.24 · 32 | 477 · ∞ · 15 | 1 664 · 6.56 · 58 | 745 · 2.25 · 47 | 3.35 / 1.24 | 762 | 38 | 482 / 542 | 800 | 43.2 / **40.4 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | 72 · 1.07 · 827 · -9 % | — |
| w|9|28 | w9028 · G1 | 4 · rank | 6 (3–8) | M | 192 · 1.29 · 31 | 560 · ∞ · 17 | 1 457 · 4.44 · 63 | 789 · 2.14 · 47 | 2.62 / 1.29 | 750 | 40 | 465 / 556 | 800 | 43.3 / **39.2 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | -22 · 0.98 · 726 · -28 % | — |
| w|9|29 | w9029 · G1 | 4 · rank | 6 (3–8) | ✗ | 151 · 1.19 · 34 | 409 · ∞ · 13 | 1 638 · 5.37 · 61 | 593 · 1.93 · 43 | 2.83 / 1.19 | 698 | 38 | 472 / 563 | 800 | 40.0 / **36.2 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 160 · 1.19 · 572 · -36 % | — |
| w|9|30 | w9030 · G1 | 4 · rank | 6 (3–8) | ✗ | 55 · 1.07 · 32 | 561 · ∞ · 17 | 1 817 · 6.63 · 62 | 909 · 3.25 · 43 | 3.65 / 1.07 | 836 | 38 | 486 / 508 | 800 | 47.2 / **46.0 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -267 · 0.77 · 737 · -10 % | — |
| w|9|31 | w9031 · G1 | 4 · rank | 6 (3–8) | ✗ | 109 · 1.14 · 32 | 378 · ∞ · 13 | 1 608 · 4.54 · 63 | 441 · 1.63 · 44 | 2.44 / 1.14 | 634 | 38 | 493 / 513 | 800 | 35.5 / **34.7 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -55 · 0.95 · 827 · -25 % | — |
| w|9|32 | w9032 · G1 | 4 · rank | 6 (3–8) | ✗ | 45 · 1.06 · 33 | 498 · ∞ · 17 | 1 618 · 3.95 · 65 | 646 · 1.83 · 50 | 2.28 / 1.06 | 702 | 41 | 472 / 563 | 800 | 40.2 / **36.4 %** | 0 (0.00 %) · 0 | 38 / 0 / 0 | -209 · 0.82 · 692 · -11 % | — |
| w|9|33 | w9033 · G1 | 4 · rank | 6 (3–8) | ✗ | 118 · 1.15 · 34 | 560 · ∞ · 17 | 2 031 · 8.95 · 62 | 681 · 2.05 · 46 | 4.05 / 1.15 | 847 | 40 | 472 / 484 | 800 | 48.6 / **48.0 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | -109 · 0.90 · 693 · -11 % | — |
| w|9|34 | w9034 · G1 | 4 · rank | 6 (3–8) | ✗ | -65 · 0.92 · 31 | 639 · ∞ · 17 | 1 874 · 9.41 · 61 | 563 · 1.90 · 44 | 4.08 / 0.92 | 753 | 38 | 545 / 550 | 800 | 39.8 / **39.6 %** | 0 (0.00 %) · 0 | 39 / 0 / 0 | -138 · 0.86 · 737 · -10 % | — |
| w|9|35 | w9035 · G1 | 4 · rank | 6 (3–8) | M | 200 · 1.25 · 35 | 596 · ∞ · 17 | 1 738 · 5.73 · 59 | 748 · 2.13 · 49 | 3.04 / 1.25 | 821 | 40 | 472 / 563 | 800 | 47.1 / **42.6 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | -159 · 0.87 · 693 · -11 % | — |
| w|9|36 | w9036 · G1 | 4 · rank | 6 (3–8) | M | 152 · 1.24 · 30 | 528 · ∞ · 16 | 1 360 · 3.88 · 61 | 916 · 3.06 · 48 | 2.73 / 1.24 | 739 | 39 | 407 / 468 | 800 | 45.8 / **42.6 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -12 · 0.99 · 827 · -25 % | — |
| w|9|37 | w9037 · G1 | 4 · rank | 6 (3–8) | ✗ | 101 · 1.16 · 29 | 683 · ∞ · 18 | 1 626 · 6.00 · 61 | 861 · 2.83 · 43 | 3.33 / 1.16 | 818 | 38 | 492 / 552 | 800 | 45.9 / **42.9 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | 270 · 1.32 · 737 · -10 % | — |
| w|9|38 | w9038 · G1 | 4 · rank | 6 (3–8) | ✗ | 102 · 1.16 · 31 | 594 · ∞ · 17 | 1 952 · 8.15 · 64 | 919 · 3.53 · 43 | 4.28 / 1.16 | 892 | 39 | 319 / 404 | 800 | 62.0 / **55.5 %** | 0 (0.00 %) · 0 | 51 / 0 / 0 | -161 · 0.84 · 827 · -9 % | — |
| w|9|39 | w9039 · G1 | 4 · rank | 6 (3–8) | M | 197 · 1.31 · 31 | 588 · ∞ · 17 | 1 498 · 4.80 · 55 | 781 · 2.35 · 46 | 2.82 / 1.31 | 766 | 37 | 454 / 514 | 800 | 44.9 / **41.9 %** | 0 (0.00 %) · 0 | 52 / 0 / 0 | 26 · 1.03 · 693 · -29 % | — |
| w|9|40 | w9040 · G1 | 4 · rank | 6 (3–8) | ✗ | 50 · 1.06 · 32 | 649 · ∞ · 19 | 2 258 · 8.84 · 69 | 788 · 2.54 · 45 | 4.15 / 1.06 | 936 | 41 | 542 / 564 | 800 | 49.7 / **48.6 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -153 · 0.86 · 726 · -10 % | — |
| w|9|41 | w9041 · G1 | 4 · rank | 6 (3–8) | ✗ | 68 · 1.08 · 33 | 687 · ∞ · 21 | 2 033 · 8.42 · 62 | 780 · 2.79 · 42 | 4.10 / 1.08 | 892 | 40 | 495 / 563 | 800 | 49.8 / **46.3 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | 133 · 1.15 · 726 · -28 % | — |
| w|9|42 | w9042 · G1 | 4 · rank | 6 (3–8) | ✗ | 124 · 1.19 · 33 | 808 · ∞ · 21 | 1 807 · 7.08 · 60 | 908 · 3.48 · 41 | 3.92 / 1.19 | 912 | 39 | 400 / 461 | 800 | 57.0 / **53.0 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | 105 · 1.12 · 693 · -29 % | — |
| w|9|43 | w9043 · G1 | 4 · rank | 6 (3–8) | ✗ | 34 · 1.04 · 31 | 645 · ∞ · 18 | 1 334 · 3.37 · 60 | 384 · 1.48 · 44 | 1.97 / 1.04 | 599 | 38 | 472 / 529 | 800 | 34.4 / **32.3 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | 203 · 1.23 · 688 · -30 % | — |
| w|9|44 | w9044 · G1 | 4 · rank | 6 (3–8) | M | 211 · 1.33 · 31 | 638 · ∞ · 19 | 1 650 · 4.97 · 58 | 570 · 1.74 · 47 | 2.68 / 1.33 | 767 | 39 | 488 / 549 | 800 | 43.2 / **40.4 %** | 0 (0.00 %) · 0 | 51 / 0 / 0 | 66 · 1.08 · 726 · -28 % | — |
| w|9|45 | w9045 · G1 | 4 · rank | 6 (3–8) | M | 333 · 1.66 · 30 | 776 · ∞ · 21 | 1 634 · 4.09 · 67 | 760 · 2.46 · 47 | 2.74 / 1.66 | 876 | 41 | 320 / 376 | 800 | 60.8 / **56.4 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -194 · 0.81 · 706 · -10 % | — |
| w|9|46 | w9046 · G1 | 4 · rank | 6 (3–8) | M | 185 · 1.22 · 36 | 647 · ∞ · 18 | 1 874 · 7.69 · 59 | 893 · 3.05 · 42 | 3.99 / 1.22 | 900 | 39 | 486 / 577 | 800 | 50.8 / **46.0 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | 98 · 1.13 · 422 · -48 % | — |
| w|9|47 | w9047 · G1 | 4 · rank | 6 (3–8) | M | 264 · 1.41 · 32 | 559 · ∞ · 16 | 1 687 · 6.97 · 59 | 727 · 2.37 · 45 | 3.58 / 1.41 | 809 | 38 | 323 / 419 | 800 | 55.9 / **49.4 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | -164 · 0.86 · 839 · -9 % | — |
| w|9|48 | w9048 · G1 | 4 · rank | 6 (3–8) | ✗ | 5 · 1.01 · 33 | 646 · ∞ · 18 | 2 128 · 12.60 · 57 | 778 · 2.49 · 45 | 5.36 / 1.01 | 889 | 38 | 491 / 563 | 800 | 49.9 / **46.2 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | 337 · 1.49 · 546 · -37 % | — |
| w|9|49 | w9049 · G1 | 4 · rank | 6 (3–8) | M | 399 · 1.81 · 30 | 674 · ∞ · 19 | 1 887 · 12.35 · 62 | 779 · 2.38 · 46 | 5.51 / 1.81 | 935 | 39 | 388 / 442 | 800 | 59.3 / **55.5 %** | 0 (0.00 %) · 0 | 38 / 0 / 0 | 155 · 1.15 · 692 · -11 % | — |
| w|9|50 | w9050 · G1 | 4 · rank | 6 (3–8) | ✗ | 42 · 1.05 · 31 | 714 · ∞ · 19 | 1 690 · 5.02 · 64 | 691 · 2.37 · 44 | 2.82 / 1.05 | 784 | 40 | 472 / 563 | 800 | 45.0 / **40.7 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 285 · 1.38 · 422 · -18 % | — |
| w|9|51 | w9051 · G1 | 4 · rank | 6 (3–8) | M | 479 · 1.75 · 35 | 441 · ∞ · 15 | 1 650 · 6.73 · 58 | 458 · 1.58 · 47 | 3.36 / 1.58 | 757 | 39 | 465 / 549 | 800 | 43.8 / **39.9 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -176 · 0.84 · 838 · -9 % | — |
| w|9|52 | w9052 · G1 | 4 · rank | 6 (3–8) | M | 191 · 1.24 · 35 | 594 · ∞ · 18 | 2 029 · 7.71 · 66 | 742 · 2.44 · 45 | 3.79 / 1.24 | 889 | 41 | 472 / 563 | 800 | 51.0 / **46.2 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | 87 · 1.10 · 555 · -13 % | — |
| w|9|53 | w9053 · G1 | 4 · rank | 6 (3–8) | M | 166 · 1.21 · 35 | 611 · ∞ · 19 | 1 829 · 4.89 · 61 | 699 · 2.00 · 49 | 2.70 / 1.21 | 826 | 41 | 500 / 577 | 800 | 45.9 / **42.3 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | -36 · 0.96 · 555 · -13 % | — |
| w|9|54 | w9054 · G1 | 4 · rank | 6 (3–8) | M | 273 · 1.42 · 32 | 653 · ∞ · 19 | 2 236 · 24.46 · 63 | 820 · 2.41 · 48 | 9.43 / 1.42 | 995 | 40 | 482 / 535 | 800 | 56.4 / **53.2 %** | 0 (0.00 %) · 0 | 50 / 0 / 0 | 149 · 1.18 · 555 · -13 % | — |
| w|9|55 | w9055 · G1 | 4 · rank | 6 (3–8) | M | 197 · 1.31 · 32 | 489 · ∞ · 17 | 1 742 · 4.61 · 60 | 914 · 3.46 · 44 | 3.13 / 1.31 | 836 | 38 | 349 / 404 | 800 | 55.8 / **52.0 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | -202 · 0.82 · 688 · -11 % | — |
| w|9|56 | w9056 · G1 | 4 · rank | 6 (3–8) | ✗ | 127 · 1.16 · 34 | 735 · ∞ · 18 | 1 846 · 5.54 · 65 | 892 · 2.95 · 46 | 3.21 / 1.16 | 900 | 41 | 499 / 559 | 800 | 50.1 / **46.9 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | 273 · 1.33 · 555 · -13 % | — |
| w|9|57 | w9057 · G1 | 4 · rank | 6 (3–8) | M | 181 · 1.28 · 33 | 599 · ∞ · 18 | 1 812 · 6.92 · 66 | 730 · 2.04 · 49 | 3.41 / 1.28 | 831 | 42 | 386 / 446 | 800 | 52.9 / **49.1 %** | 0 (0.00 %) · 0 | 50 / 0 / 0 | -346 · 0.74 · 827 · -9 % | — |
| w|9|58 | w9058 · G1 | 4 · rank | 6 (3–8) | ✗ | 32 · 1.04 · 33 | 695 · ∞ · 19 | 1 684 · 4.69 · 63 | 630 · 2.13 · 43 | 2.62 / 1.04 | 760 | 40 | 528 / 619 | 800 | 41.0 / **37.3 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | 545 · 2.03 · 555 · -37 % | — |
| w|9|59 | w9059 · G1 | 4 · rank | 6 (3–8) | M | 305 · 1.48 · 30 | 567 · ∞ · 14 | 1 780 · 5.59 · 63 | 606 · 1.94 · 46 | 3.00 / 1.48 | 814 | 38 | 492 / 545 | 800 | 45.7 / **43.1 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | 109 · 1.12 · 726 · -28 % | — |
| w|9|60 | w9060 · G1 | 4 · rank | 6 (3–8) | ✗ | 139 · 1.17 · 34 | 699 · ∞ · 19 | 1 585 · 4.48 · 67 | 297 · 1.37 · 43 | 2.34 / 1.17 | 680 | 41 | 499 / 559 | 800 | 37.8 / **35.4 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | 35 · 1.04 · 726 · -28 % | — |
| w|9|61 | w9061 · G1 | 4 · rank | 6 (3–8) | M | 337 · 1.68 · 29 | 728 · ∞ · 20 | 1 700 · 3.82 · 65 | 491 · 1.65 · 47 | 2.38 / 1.65 | 814 | 40 | 322 / 396 | 800 | 56.4 / **51.1 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -13 · 0.99 · 561 · -13 % | — |
| w|9|62 | w9062 · G1 | 4 · rank | 6 (3–8) | M | 249 · 1.38 · 33 | 536 · ∞ · 17 | 1 749 · 7.01 · 62 | 782 · 2.11 · 51 | 3.50 / 1.38 | 829 | 41 | 478 / 549 | 800 | 47.2 / **43.7 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | -19 · 0.98 · 737 · -10 % | — |
| w|9|63 | w9063 · G1 | 4 · rank | 6 (3–8) | M | 288 · 1.44 · 32 | 849 · ∞ · 23 | 1 714 · 5.30 · 60 | 648 · 2.02 · 46 | 2.92 / 1.44 | 875 | 40 | 313 / 404 | 800 | 61.4 / **54.4 %** | 0 (0.00 %) · 0 | 39 / 0 / 0 | -134 · 0.86 · 726 · -10 % | — |
| w|9|64 | w9064 · G1 | 4 · rank | 6 (3–8) | M | 374 · 1.58 · 34 | 587 · ∞ · 19 | 1 752 · 5.10 · 58 | 869 · 2.53 · 47 | 3.07 / 1.58 | 896 | 40 | 313 / 404 | 800 | 62.9 / **55.7 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -22 · 0.98 · 561 · -13 % | — |
| w|9|65 | w9065 · G1 | 4 · rank | 6 (3–8) | M | 224 · 1.34 · 33 | 663 · ∞ · 19 | 1 433 · 4.40 · 54 | 489 · 1.63 · 46 | 2.46 / 1.34 | 702 | 38 | 484 / 549 | 800 | 39.7 / **37.0 %** | 0 (0.00 %) · 0 | 52 / 0 / 0 | -135 · 0.88 · 827 · -25 % | — |
| w|9|66 | w9066 · G1 | 4 · rank | 6 (3–8) | ✗ | 66 · 1.08 · 30 | 663 · ∞ · 17 | 1 656 · 5.15 · 62 | 791 · 2.44 · 44 | 2.89 / 1.08 | 794 | 38 | 528 / 549 | 800 | 42.8 / **41.8 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -201 · 0.82 · 826 · -25 % | — |
| w|9|67 | w9067 · G1 | 4 · rank | 6 (3–8) | M | 160 · 1.25 · 32 | 684 · ∞ · 18 | 1 735 · 4.88 · 65 | 678 · 2.05 · 45 | 2.73 / 1.25 | 814 | 40 | 442 / 502 | 800 | 48.4 / **45.1 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -197 · 0.83 · 827 · -25 % | — |
| w|9|68 | w9068 · G1 | 4 · rank | 6 (3–8) | ✗ | 154 · 1.19 · 33 | 582 · ∞ · 16 | 1 919 · 5.88 · 63 | 551 · 1.84 · 43 | 2.97 / 1.19 | 801 | 39 | 472 / 484 | 800 | 46.0 / **45.3 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | -42 · 0.95 · 555 · -37 % | — |
| w|9|69 | w9069 · G1 | 4 · rank | 6 (3–8) | M | 356 · 1.73 · 31 | 727 · ∞ · 19 | 1 975 · 7.79 · 67 | 616 · 1.89 · 44 | 3.81 / 1.73 | 919 | 40 | 373 / 396 | 800 | 59.5 / **57.7 %** | 0 (0.00 %) · 0 | 51 / 0 / 0 | 101 · 1.12 · 603 · -34 % | — |
| w|9|70 | w9070 · G1 | 4 · rank | 6 (3–8) | M | 289 · 1.43 · 33 | 589 · ∞ · 17 | 1 659 · 4.69 · 65 | 775 · 2.35 · 45 | 2.83 / 1.43 | 828 | 40 | 492 / 545 | 800 | 46.4 / **43.8 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -105 · 0.90 · 706 · -10 % | — |
| w|9|71 | w9071 · G1 | 4 · rank | 6 (3–8) | M | 170 · 1.26 · 31 | 714 · ∞ · 19 | 1 762 · 7.21 · 57 | 782 · 2.62 · 41 | 3.70 / 1.26 | 857 | 37 | 393 / 454 | 800 | 54.0 / **50.2 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 57 · 1.07 · 827 · -25 % | — |
| w|9|72 | w9072 · G1 | 4 · rank | 6 (3–8) | M | 392 · 1.83 · 29 | 503 · ∞ · 13 | 1 765 · 8.43 · 60 | 994 · 3.25 · 47 | 4.50 / 1.83 | 914 | 37 | 305 / 342 | 800 | 64.8 / **61.5 %** | 0 (0.00 %) · 0 | 39 / 0 / 0 | -143 · 0.85 · 726 · -10 % | — |
| w|9|73 | w9073 · G1 | 4 · rank | 6 (3–8) | M | 313 · 1.48 · 34 | 575 · ∞ · 17 | 1 730 · 8.15 · 58 | 524 · 1.80 · 44 | 3.81 / 1.48 | 785 | 38 | 313 / 404 | 800 | 55.1 / **48.9 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -80 · 0.93 · 827 · -25 % | — |
| w|9|74 | w9074 · G1 | 4 · rank | 6 (3–8) | ✗ | 44 · 1.05 · 34 | 613 · ∞ · 17 | 1 541 · 4.69 · 60 | 762 · 2.08 · 50 | 2.61 / 1.05 | 740 | 40 | 491 / 563 | 800 | 41.5 / **38.4 %** | 0 (0.00 %) · 0 | 38 / 0 / 0 | -224 · 0.82 · 839 · -9 % | — |
| w|9|75 | w9075 · G1 | 4 · rank | 6 (3–8) | ✗ | 114 · 1.14 · 32 | 568 · ∞ · 19 | 1 993 · 9.64 · 61 | 883 · 3.04 · 44 | 4.61 / 1.14 | 890 | 39 | 472 / 493 | 800 | 51.0 / **49.8 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 8 · 1.01 · 567 · -13 % | — |
| w|9|76 | w9076 · G1 | 4 · rank | 6 (3–8) | ✗ | 53 · 1.07 · 32 | 567 · ∞ · 17 | 1 908 · 5.64 · 63 | 537 · 1.78 · 43 | 2.83 / 1.07 | 767 | 39 | 551 / 619 | 800 | 40.3 / **37.6 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | 132 · 1.16 · 639 · -12 % | — |
| w|9|77 | w9077 · G1 | 4 · rank | 6 (3–8) | ✗ | -3 · 1.00 · 32 | 652 · ∞ · 18 | 1 973 · 6.63 · 65 | 1 099 · 3.88 · 47 | 3.84 / 1.00 | 930 | 40 | 486 / 508 | 800 | 52.5 / **51.2 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | -56 · 0.95 · 839 · -24 % | — |
| w|9|78 | w9078 · G1 | 4 · rank | 6 (3–8) | ✗ | 36 · 1.04 · 32 | 559 · ∞ · 18 | 1 639 · 4.61 · 63 | 624 · 2.24 · 38 | 2.63 / 1.04 | 715 | 38 | 507 / 528 | 800 | 39.4 / **38.5 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -25 · 0.98 · 839 · -24 % | — |
| w|9|79 | w9079 · G1 | 4 · rank | 6 (3–8) | ✗ | 152 · 1.19 · 35 | 641 · ∞ · 18 | 1 693 · 4.38 · 61 | 473 · 1.61 · 46 | 2.39 / 1.19 | 740 | 40 | 501 / 563 | 800 | 41.0 / **38.4 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 332 · 1.57 · 555 · -37 % | — |
| w|9|80 | w9080 · G1 | 4 · rank | 6 (3–8) | M | 345 · 1.53 · 33 | 736 · ∞ · 19 | 1 814 · 49.39 · 54 | 775 · 2.57 · 45 | 17.83 / 1.53 | 917 | 38 | 393 / 454 | 800 | 57.8 / **53.7 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -166 · 0.84 · 693 · -29 % | — |
| w|9|81 | w9081 · G1 | 4 · rank | 6 (3–8) | M | 161 · 1.24 · 30 | 520 · ∞ · 17 | 1 959 · 5.62 · 66 | 767 · 2.32 · 44 | 3.06 / 1.24 | 852 | 39 | 335 / 374 | 800 | 57.9 / **55.0 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | -26 · 0.98 · 726 · -10 % | — |
| w|9|82 | w9082 · G1 | 4 · rank | 6 (3–8) | M | 412 · 1.84 · 30 | 537 · ∞ · 16 | 1 877 · 5.87 · 64 | 925 · 3.16 · 45 | 3.62 / 1.84 | 938 | 39 | 322 / 396 | 800 | 64.9 / **58.9 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | -129 · 0.89 · 826 · -9 % | — |
| w|9|83 | w9083 · G1 | 4 · rank | 6 (3–8) | ✗ | 4 · 1.01 · 34 | 433 · ∞ · 15 | 1 766 · 6.43 · 66 | 365 · 1.47 · 45 | 2.97 / 1.01 | 642 | 40 | 542 / 554 | 800 | 34.1 / **33.6 %** | 0 (0.00 %) · 0 | 50 / 0 / 0 | 106 · 1.12 · 693 · -29 % | — |
| w|9|84 | w9084 · G1 | 4 · rank | 6 (3–8) | M | 183 · 1.23 · 34 | 585 · ∞ · 17 | 1 822 · 21.12 · 58 | 891 · 2.76 · 49 | 8.37 / 1.23 | 870 | 40 | 528 / 535 | 800 | 46.9 / **46.5 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -220 · 0.80 · 827 · -25 % | — |
| w|9|85 | w9085 · G1 | 4 · rank | 6 (3–8) | ✗ | 20 · 1.03 · 29 | 770 · ∞ · 21 | 1 888 · 7.33 · 64 | 610 · 1.94 · 43 | 3.44 / 1.03 | 822 | 39 | 451 / 512 | 800 | 48.3 / **45.1 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | 56 · 1.06 · 726 · -10 % | — |
| w|9|86 | w9086 · G1 | 4 · rank | 6 (3–8) | M | 140 · 1.21 · 33 | 604 · ∞ · 16 | 1 919 · 6.95 · 63 | 811 · 2.40 · 46 | 3.52 / 1.21 | 869 | 40 | 410 / 470 | 800 | 53.6 / **49.9 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | -116 · 0.89 · 706 · -10 % | — |
| w|9|87 | w9087 · G1 | 4 · rank | 6 (3–8) | M | 217 · 1.34 · 30 | 516 · ∞ · 16 | 1 989 · 7.51 · 65 | 1 124 · 4.04 · 48 | 4.30 / 1.34 | 962 | 40 | 393 / 454 | 800 | 60.6 / **56.3 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -223 · 0.80 · 839 · -24 % | — |
| w|9|88 | w9088 · G1 | 4 · rank | 6 (3–8) | ✗ | 98 · 1.12 · 35 | 708 · ∞ · 19 | 2 031 · 8.47 · 60 | 765 · 2.21 · 49 | 3.93 / 1.12 | 901 | 41 | 516 / 577 | 800 | 49.2 / **46.1 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | 317 · 1.42 · 573 · -35 % | — |
| w|9|89 | w9089 · G1 | 4 · rank | 6 (3–8) | M | 209 · 1.26 · 34 | 766 · ∞ · 20 | 1 856 · 5.27 · 68 | 508 · 1.71 · 46 | 2.75 / 1.26 | 835 | 42 | 472 / 563 | 800 | 47.9 / **43.3 %** | 0 (0.00 %) · 0 | 38 / 0 / 0 | 130 · 1.16 · 692 · -29 % | — |
| w|9|90 | w9090 · G1 | 4 · rank | 6 (3–8) | M | 221 · 1.27 · 36 | 738 · ∞ · 20 | 1 928 · 8.61 · 62 | 622 · 1.89 · 47 | 3.92 / 1.27 | 877 | 41 | 472 / 563 | 800 | 50.3 / **45.6 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -237 · 0.79 · 693 · -11 % | — |
| w|9|91 | w9091 · G1 | 4 · rank | 6 (3–8) | M | 255 · 1.32 · 36 | 791 · ∞ · 21 | 1 708 · 4.65 · 63 | 781 · 2.77 · 42 | 2.91 / 1.32 | 884 | 40 | 472 / 563 | 800 | 50.7 / **45.9 %** | 0 (0.00 %) · 0 | 52 / 0 / 0 | 94 · 1.11 · 838 · -24 % | — |
| w|9|92 | w9092 · G1 | 4 · rank | 6 (3–8) | ✗ | 87 · 1.11 · 34 | 671 · ∞ · 20 | 1 672 · 4.00 · 65 | 878 · 3.02 · 45 | 2.71 / 1.11 | 827 | 41 | 501 / 563 | 800 | 45.9 / **42.9 %** | 0 (0.00 %) · 0 | 40 / 0 / 0 | -207 · 0.81 · 693 · -11 % | — |
| w|9|93 | w9093 · G1 | 4 · rank | 6 (3–8) | M | 504 · 2.07 · 29 | 695 · ∞ · 17 | 1 673 · 5.01 · 59 | 824 · 2.45 · 46 | 3.17 / 2.07 | 924 | 38 | 320 / 373 | 800 | 64.2 / **59.7 %** | 0 (0.00 %) · 0 | 52 / 0 / 0 | -88 · 0.91 · 692 · -11 % | — |
| w|9|94 | w9094 · G1 | 4 · rank | 6 (3–8) | ✗ | 86 · 1.11 · 31 | 659 · ∞ · 18 | 1 897 · 9.44 · 58 | 672 · 2.03 · 45 | 4.19 / 1.11 | 828 | 38 | 528 / 619 | 800 | 44.6 / **40.6 %** | 0 (0.00 %) · 0 | 40 / 0 / 0 | 223 · 1.27 · 592 · -13 % | — |
| w|9|95 | w9095 · G1 | 4 · rank | 6 (3–8) | ✗ | 129 · 1.16 · 34 | 633 · ∞ · 19 | 2 013 · 6.42 · 67 | 672 · 2.03 · 45 | 3.20 / 1.16 | 862 | 41 | 486 / 493 | 800 | 48.6 / **48.2 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | -47 · 0.95 · 703 · -11 % | — |
| w|9|96 | w9096 · G1 | 4 · rank | 6 (3–8) | ✗ | 28 · 1.03 · 33 | 710 · ∞ · 18 | 1 689 · 5.86 · 61 | 1 125 · 5.89 · 43 | 4.26 / 1.03 | 888 | 39 | 528 / 619 | 800 | 47.8 / **43.6 %** | 0 (0.00 %) · 0 | 51 / 0 / 0 | -235 · 0.79 · 827 · -9 % | — |
| w|9|97 | w9097 · G1 | 4 · rank | 6 (3–8) | ✗ | 151 · 1.19 · 34 | 607 · ∞ · 19 | 1 907 · 7.31 · 61 | 730 · 2.15 · 51 | 3.55 / 1.19 | 849 | 41 | 472 / 563 | 800 | 48.7 / **44.1 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | 91 · 1.10 · 555 · -37 % | — |
| w|9|98 | w9098 · G1 | 4 · rank | 6 (3–8) | ✗ | 55 · 1.07 · 33 | 568 · ∞ · 16 | 1 734 · 6.10 · 63 | 415 · 1.48 · 48 | 2.88 / 1.07 | 693 | 40 | 472 / 563 | 800 | 39.7 / **36.0 %** | 0 (0.00 %) · 0 | 35 / 0 / 0 | -241 · 0.78 · 826 · -9 % | — |
| w|9|99 | w9099 · G1 | 4 · rank | 6 (3–8) | ✗ | -20 · 0.98 · 32 | 673 · ∞ · 20 | 1 678 · 4.91 · 59 | 830 · 3.02 · 40 | 2.97 / 0.98 | 790 | 38 | 528 / 619 | 800 | 42.6 / **38.8 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | -133 · 0.87 · 839 · -9 % | — |
| w|9|100 | w9100 · G1 | 4 · rank | 6 (3–8) | M | 298 · 1.46 · 33 | 581 · ∞ · 17 | 1 261 · 3.29 · 61 | 793 · 2.36 · 48 | 2.37 / 1.46 | 733 | 40 | 329 / 404 | 800 | 50.3 / **45.6 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | -9 · 0.99 · 561 · -13 % | — |
| w|9|101 | w9101 · G1 | 4 · rank | 6 (3–8) | M | 333 · 1.67 · 30 | 724 · ∞ · 19 | 1 970 · 8.49 · 58 | 806 · 2.59 · 44 | 4.25 / 1.67 | 958 | 38 | 357 / 418 | 800 | 63.3 / **58.6 %** | 0 (0.00 %) · 0 | 53 / 0 / 0 | -93 · 0.92 · 706 · -10 % | — |
| w|9|102 | w9102 · G1 | 4 · rank | 6 (3–8) | M | 367 · 1.74 · 32 | 484 · ∞ · 16 | 1 835 · 5.31 · 66 | 860 · 2.68 · 47 | 3.25 / 1.74 | 887 | 40 | 378 / 432 | 800 | 57.0 / **53.3 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | -206 · 0.82 · 706 · -10 % | — |
| w|9|103 | w9103 · G1 | 4 · rank | 6 (3–8) | ✗ | -2 · 1.00 · 30 | 703 · ∞ · 18 | 2 040 · 7.37 · 64 | 830 · 2.48 · 46 | 3.62 / 1.00 | 893 | 40 | 551 / 619 | 800 | 46.9 / **43.8 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | 32 · 1.03 · 592 · -13 % | — |
| w|9|104 | w9104 · G1 | 4 · rank | 6 (3–8) | ✗ | 35 · 1.04 · 34 | 580 · ∞ · 20 | 1 643 · 5.00 · 58 | 759 · 2.75 · 42 | 2.93 / 1.04 | 755 | 38 | 489 / 511 | 800 | 42.4 / **41.4 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 178 · 1.26 · 413 · -18 % | — |
| w|9|105 | w9105 · G1 | 4 · rank | 6 (3–8) | ✗ | 151 · 1.19 · 32 | 645 · ∞ · 18 | 1 835 · 7.23 · 65 | 843 · 2.53 · 45 | 3.65 / 1.19 | 868 | 40 | 472 / 563 | 800 | 49.8 / **45.1 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | -252 · 0.74 · 726 · -10 % | — |
| w|9|106 | w9106 · G1 | 4 · rank | 6 (3–8) | M | 230 · 1.36 · 30 | 673 · ∞ · 18 | 1 787 · 6.30 · 64 | 1 040 · 3.84 · 43 | 3.83 / 1.36 | 932 | 39 | 465 / 468 | 800 | 53.9 / **53.7 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | 29 · 1.03 · 693 · -11 % | — |
| w|9|107 | w9107 · G1 | 4 · rank | 6 (3–8) | ✗ | 63 · 1.08 · 33 | 610 · ∞ · 19 | 1 872 · 8.71 · 61 | 567 · 1.89 · 45 | 3.89 / 1.08 | 778 | 40 | 528 / 619 | 800 | 41.9 / **38.2 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | 153 · 1.21 · 555 · -37 % | — |
| w|9|108 | w9108 · G1 | 4 · rank | 6 (3–8) | M | 375 · 1.58 · 32 | 695 · ∞ · 18 | 2 013 · 6.48 · 65 | 796 · 2.51 · 46 | 3.52 / 1.58 | 970 | 40 | 465 / 479 | 800 | 56.1 / **55.2 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -234 · 0.79 · 827 · -9 % | — |
| w|9|109 | w9109 · G1 | 4 · rank | 6 (3–8) | M | 274 · 1.34 · 36 | 685 · ∞ · 17 | 1 971 · 14.86 · 61 | 874 · 2.94 · 42 | 6.38 / 1.34 | 951 | 39 | 528 / 619 | 800 | 51.2 / **46.7 %** | 0 (0.00 %) · 0 | 53 / 0 / 0 | -69 · 0.94 · 827 · -25 % | — |
| w|9|110 | w9110 · G1 | 4 · rank | 6 (3–8) | ✗ | 94 · 1.12 · 32 | 635 · ∞ · 19 | 1 807 · 4.77 · 68 | 580 · 1.89 · 46 | 2.59 / 1.12 | 779 | 41 | 472 / 479 | 800 | 44.7 / **44.3 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | 31 · 1.03 · 693 · -11 % | — |
| w|9|111 | w9111 · G1 | 4 · rank | 6 (3–8) | M | 192 · 1.24 · 35 | 515 · ∞ · 14 | 1 980 · 5.57 · 67 | 715 · 2.13 · 46 | 2.98 / 1.24 | 850 | 40 | 472 / 563 | 800 | 48.8 / **44.2 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | -76 · 0.93 · 726 · -10 % | — |
| w|9|112 | w9112 · G1 | 4 · rank | 6 (3–8) | M | 307 · 1.49 · 31 | 553 · ∞ · 17 | 2 066 · 9.68 · 67 | 958 · 4.01 · 42 | 5.06 / 1.49 | 971 | 39 | 482 / 535 | 800 | 55.0 / **51.9 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | -348 · 0.73 · 839 · -9 % | — |
| w|9|113 | w9113 · G1 | 4 · rank | 6 (3–8) | M | 145 · 1.22 · 32 | 406 · ∞ · 12 | 1 901 · 8.09 · 60 | 661 · 2.02 · 45 | 3.78 / 1.22 | 778 | 37 | 355 / 419 | 800 | 51.6 / **47.5 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 35 · 1.04 · 838 · -24 % | — |
| w|9|114 | w9114 · G1 | 4 · rank | 6 (3–8) | ✗ | 147 · 1.19 · 33 | 710 · ∞ · 18 | 1 897 · 7.81 · 63 | 765 · 2.14 · 48 | 3.71 / 1.19 | 880 | 40 | 486 / 563 | 800 | 49.7 / **45.7 %** | 0 (0.00 %) · 0 | 37 / 0 / 0 | 6 · 1.01 · 737 · -10 % | — |
| w|9|115 | w9115 · G1 | 4 · rank | 6 (3–8) | M | 289 · 1.46 · 31 | 537 · ∞ · 17 | 1 726 · 6.40 · 64 | 513 · 1.77 · 44 | 3.21 / 1.46 | 766 | 39 | 465 / 549 | 800 | 44.3 / **40.4 %** | 0 (0.00 %) · 0 | 56 / 0 / 0 | -241 · 0.76 · 693 · -11 % | — |
| w|9|116 | w9116 · G1 | 4 · rank | 6 (3–8) | M | 265 · 1.40 · 32 | 508 · ∞ · 15 | 1 915 · 8.26 · 61 | 983 · 3.83 · 45 | 4.50 / 1.40 | 918 | 38 | 338 / 418 | 800 | 62.2 / **56.1 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | 317 · 1.43 · 705 · -29 % | — |
| w|9|117 | w9117 · G1 | 4 · rank | 6 (3–8) | M | 264 · 1.41 · 31 | 537 · ∞ · 16 | 1 832 · 5.66 · 63 | 786 · 2.25 · 47 | 3.11 / 1.41 | 854 | 39 | 362 / 423 | 800 | 56.1 / **51.9 %** | 0 (0.00 %) · 0 | 40 / 0 / 0 | -152 · 0.87 · 693 · -11 % | — |
| w|9|118 | w9118 · G1 | 4 · rank | 6 (3–8) | M | 218 · 1.34 · 31 | 544 · ∞ · 16 | 1 667 · 5.03 · 57 | 715 · 2.14 · 46 | 2.84 / 1.34 | 786 | 38 | 395 / 456 | 800 | 49.4 / **45.9 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -58 · 0.95 · 692 · -11 % | — |
| w|9|119 | w9119 · G1 | 4 · rank | 6 (3–8) | ✗ | 150 · 1.18 · 36 | 535 · ∞ · 17 | 2 120 · 16.97 · 61 | 694 · 2.09 · 45 | 6.75 / 1.18 | 875 | 40 | 486 / 577 | 800 | 49.4 / **44.7 %** | 0 (0.00 %) · 0 | 51 / 0 / 0 | -75 · 0.93 · 827 · -25 % | — |
| w|9|120 | w9120 · G1 | 4 · rank | 6 (3–8) | ✗ | 1 · 1.00 · 33 | 667 · ∞ · 18 | 1 785 · 7.70 · 59 | 363 · 1.51 · 42 | 3.40 / 1.00 | 704 | 38 | 474 / 566 | 800 | 40.3 / **36.5 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 113 · 1.11 · 706 · -10 % | — |
| w|9|121 | w9121 · G1 | 4 · rank | 6 (3–8) | M | 215 · 1.32 · 34 | 660 · ∞ · 19 | 1 713 · 4.81 · 64 | 748 · 2.48 · 42 | 2.87 / 1.32 | 834 | 40 | 410 / 470 | 800 | 51.5 / **47.9 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -130 · 0.87 · 839 · -9 % | — |
| w|9|122 | w9122 · G1 | 4 · rank | 6 (3–8) | M | 248 · 1.38 · 31 | 548 · ∞ · 15 | 1 695 · 5.27 · 62 | 770 · 2.54 · 44 | 3.06 / 1.38 | 815 | 38 | 465 / 514 | 800 | 47.1 / **44.6 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | -233 · 0.80 · 839 · -9 % | — |
| w|9|123 | w9123 · G1 | 4 · rank | 6 (3–8) | ✗ | 156 · 1.20 · 33 | 671 · ∞ · 18 | 1 682 · 5.99 · 60 | 1 121 · 3.52 · 47 | 3.57 / 1.20 | 907 | 40 | 472 / 519 | 800 | 52.0 / **49.4 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | 418 · 1.61 · 555 · -13 % | — |
| w|9|124 | w9124 · G1 | 4 · rank | 6 (3–8) | ✗ | 95 · 1.12 · 34 | 659 · ∞ · 17 | 1 524 · 3.92 · 65 | 778 · 2.52 · 45 | 2.52 / 1.12 | 764 | 40 | 501 / 563 | 800 | 42.4 / **39.7 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | -225 · 0.81 · 821 · -9 % | — |
| w|9|125 | w9125 · G1 | 4 · rank | 6 (3–8) | M | 172 · 1.27 · 30 | 628 · ∞ · 17 | 1 892 · 5.89 · 60 | 533 · 1.74 · 47 | 2.97 / 1.27 | 806 | 38 | 379 / 460 | 800 | 51.7 / **46.9 %** | 0 (0.00 %) · 0 | 53 / 0 / 0 | 212 · 1.25 · 561 · -36 % | — |
| w|9|126 | w9126 · G1 | 4 · rank | 6 (3–8) | ✗ | 67 · 1.08 · 33 | 657 · ∞ · 19 | 1 848 · 6.84 · 63 | 968 · 3.53 · 43 | 3.82 / 1.08 | 885 | 40 | 474 / 534 | 800 | 50.6 / **47.4 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | -170 · 0.87 · 827 · -9 % | — |
| w|9|127 | w9127 · G1 | 4 · rank | 6 (3–8) | M | 409 · 1.84 · 31 | 448 · ∞ · 15 | 1 936 · 7.44 · 66 | 843 · 2.96 · 42 | 4.08 / 1.84 | 909 | 38 | 373 / 389 | 800 | 58.8 / **57.6 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | 62 · 1.06 · 726 · -10 % | — |
| w|9|128 | w9128 · G1 | 4 · rank | 6 (3–8) | M | 289 · 1.45 · 32 | 797 · ∞ · 20 | 1 760 · 5.70 · 60 | 513 · 1.82 · 45 | 2.99 / 1.45 | 840 | 39 | 314 / 404 | 800 | 58.8 / **52.2 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | 190 · 1.26 · 567 · -36 % | — |
| w|9|129 | w9129 · G1 | 4 · rank | 6 (3–8) | M | 179 · 1.28 · 29 | 633 · ∞ · 19 | 1 910 · 7.99 · 61 | 744 · 2.25 · 45 | 3.84 / 1.28 | 866 | 38 | 395 / 456 | 800 | 54.5 / **50.6 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | 109 · 1.12 · 693 · -29 % | — |
| w|9|130 | w9130 · G1 | 4 · rank | 6 (3–8) | M | 152 · 1.23 · 30 | 604 · ∞ · 18 | 1 946 · 8.76 · 62 | 626 · 2.09 · 45 | 4.03 / 1.23 | 832 | 39 | 418 / 479 | 800 | 50.8 / **47.3 %** | 0 (0.00 %) · 0 | 36 / 0 / 0 | -234 · 0.82 · 838 · -9 % | — |
| w|9|131 | w9131 · G1 | 4 · rank | 6 (3–8) | A | 237 · 1.37 · 31 | 758 · ∞ · 19 | 1 821 · 6.73 · 62 | 398 · 1.43 · 47 | 3.18 / 1.37 | 804 | 40 | 338 / 418 | 800 | 54.5 / **49.1 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | 227 · 1.26 · 726 · -10 % | — |
| w|9|132 | w9132 · G1 | 4 · rank | 6 (3–8) | M | 231 · 1.36 · 31 | 768 · ∞ · 19 | 1 576 · 4.50 · 62 | 784 · 2.53 · 46 | 2.79 / 1.36 | 839 | 40 | 313 / 357 | 800 | 58.9 / **55.5 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -148 · 0.87 · 726 · -10 % | — |
| w|9|133 | w9133 · G1 | 4 · rank | 6 (3–8) | ✗ | 63 · 1.08 · 31 | 580 · ∞ · 17 | 1 986 · 5.40 · 63 | 714 · 2.56 · 45 | 3.01 / 1.08 | 836 | 39 | 528 / 535 | 800 | 45.0 / **44.7 %** | 0 (0.00 %) · 0 | 51 / 0 / 0 | -161 · 0.86 · 827 · -9 % | — |
| w|9|134 | w9134 · G1 | 4 · rank | 6 (3–8) | M | 265 · 1.42 · 31 | 640 · ∞ · 19 | 1 691 · 4.04 · 67 | 508 · 1.77 · 46 | 2.41 / 1.42 | 776 | 41 | 329 / 404 | 800 | 53.2 / **48.3 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 219 · 1.26 · 737 · -28 % | — |
| w|9|135 | w9135 · G1 | 4 · rank | 6 (3–8) | ✗ | 112 · 1.14 · 35 | 590 · ∞ · 18 | 2 143 · 19.14 · 64 | 392 · 1.50 · 41 | 7.26 / 1.14 | 810 | 40 | 491 / 563 | 800 | 45.4 / **42.0 %** | 0 (0.00 %) · 0 | 40 / 0 / 0 | -41 · 0.96 · 827 · -25 % | — |
| w|9|136 | w9136 · G1 | 4 · rank | 6 (3–8) | M | 330 · 1.52 · 33 | 484 · ∞ · 15 | 1 585 · 5.10 · 58 | 530 · 1.82 · 44 | 2.81 / 1.52 | 732 | 38 | 465 / 549 | 800 | 42.3 / **38.6 %** | 0 (0.00 %) · 0 | 52 / 0 / 0 | 59 · 1.06 · 555 · -13 % | — |
| w|9|137 | w9137 · G1 | 4 · rank | 6 (3–8) | M | 270 · 1.41 · 31 | 535 · ∞ · 15 | 1 613 · 6.18 · 59 | 791 · 2.24 · 47 | 3.28 / 1.41 | 802 | 38 | 465 / 465 | 800 | 46.4 / **46.4 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 60 · 1.06 · 726 · -10 % | — |
| w|9|138 | w9138 · G1 | 4 · rank | 6 (3–8) | ✗ | 94 · 1.14 · 29 | 584 · ∞ · 15 | 2 011 · 11.59 · 59 | 646 · 1.97 · 47 | 4.90 / 1.14 | 833 | 38 | 393 / 454 | 800 | 52.6 / **48.8 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | -238 · 0.78 · 726 · -10 % | — |
| w|9|139 | w9139 · G1 | 4 · rank | 6 (3–8) | M | 253 · 1.39 · 32 | 657 · ∞ · 18 | 1 401 · 3.93 · 60 | 564 · 1.91 · 43 | 2.41 / 1.39 | 719 | 38 | 362 / 423 | 800 | 47.2 / **43.7 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | 215 · 1.25 · 737 · -28 % | — |
| w|9|140 | w9140 · G1 | 4 · rank | 6 (3–8) | M | 170 · 1.26 · 31 | 542 · ∞ · 19 | 2 051 · 17.88 · 57 | 482 · 1.70 · 44 | 6.94 / 1.26 | 811 | 38 | 465 / 549 | 800 | 46.9 / **42.8 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 312 · 1.46 · 693 · -29 % | — |
| w|9|141 | w9141 · G1 | 4 · rank | 6 (3–8) | ✗ | 127 · 1.16 · 33 | 707 · ∞ · 20 | 1 349 · 5.22 · 54 | 693 · 2.16 · 46 | 2.85 / 1.16 | 719 | 38 | 501 / 563 | 800 | 39.9 / **37.3 %** | 0 (0.00 %) · 0 | 52 / 0 / 0 | 40 · 1.05 · 557 · -36 % | — |
| w|9|142 | w9142 · G1 | 4 · rank | 6 (3–8) | M | 134 · 1.21 · 29 | 688 · ∞ · 18 | 2 107 · 8.73 · 66 | 847 · 2.36 · 49 | 4.10 / 1.21 | 944 | 40 | 393 / 454 | 800 | 59.5 / **55.3 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | 280 · 1.39 · 560 · -13 % | — |
| w|9|143 | w9143 · G1 | 4 · rank | 6 (3–8) | M | 350 · 1.55 · 33 | 635 · ∞ · 18 | 1 915 · 5.77 · 66 | 729 · 2.31 · 45 | 3.21 / 1.55 | 907 | 40 | 329 / 404 | 800 | 62.2 / **56.4 %** | 0 (0.00 %) · 0 | 37 / 0 / 0 | 159 · 1.18 · 561 · -13 % | — |
| w|9|144 | w9144 · G1 | 4 · rank | 6 (3–8) | M | 221 · 1.34 · 32 | 422 · ∞ · 12 | 1 993 · 17.03 · 62 | 702 · 2.36 · 45 | 6.91 / 1.34 | 834 | 38 | 465 / 556 | 800 | 48.2 / **43.7 %** | 0 (0.00 %) · 0 | 50 / 0 / 0 | 366 · 1.67 · 592 · -34 % | — |
| w|9|145 | w9145 · G1 | 4 · rank | 6 (3–8) | ✗ | 160 · 1.20 · 35 | 717 · ∞ · 19 | 1 806 · 8.15 · 64 | 877 · 2.68 · 47 | 4.01 / 1.20 | 890 | 41 | 510 / 577 | 800 | 48.9 / **45.5 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 176 · 1.20 · 549 · -13 % | — |
| w|9|146 | w9146 · G1 | 4 · rank | 6 (3–8) | ✗ | -67 · 0.92 · 31 | 595 · ∞ · 17 | 1 752 · 4.99 · 62 | 548 · 1.71 · 48 | 2.54 / 0.92 | 707 | 40 | 513 / 574 | 800 | 38.7 / **36.3 %** | 0 (0.00 %) · 0 | 50 / 0 / 0 | -8 · 0.99 · 706 · -29 % | — |
| w|9|147 | w9147 · G1 | 4 · rank | 6 (3–8) | M | 235 · 1.36 · 32 | 586 · ∞ · 15 | 1 687 · 5.30 · 56 | 1 018 · 3.01 · 51 | 3.23 / 1.36 | 881 | 38 | 313 / 404 | 800 | 61.8 / **54.8 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | 236 · 1.29 · 555 · -13 % | — |
| w|9|148 | w9148 · G1 | 4 · rank | 6 (3–8) | ✗ | 108 · 1.13 · 36 | 652 · ∞ · 19 | 2 076 · 7.42 · 65 | 447 · 1.58 · 46 | 3.38 / 1.13 | 821 | 42 | 486 / 577 | 800 | 46.3 / **42.0 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | -107 · 0.90 · 826 · -9 % | — |
| w|9|149 | w9149 · G1 | 4 · rank | 6 (3–8) | ✗ | 76 · 1.09 · 33 | 690 · ∞ · 19 | 1 789 · 5.87 · 61 | 505 · 1.65 · 45 | 2.87 / 1.09 | 765 | 40 | 499 / 559 | 800 | 42.6 / **39.9 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | -59 · 0.95 · 839 · -24 % | — |
| w|9|150 | w9150 · G1 | 4 · rank | 6 (3–8) | ✗ | 148 · 1.18 · 34 | 571 · ∞ · 14 | 1 991 · 5.72 · 70 | 850 · 2.51 · 46 | 3.14 / 1.18 | 890 | 41 | 472 / 479 | 800 | 51.0 / **50.6 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -20 · 0.98 · 706 · -10 % | — |
| w|9|151 | w9151 · G1 | 4 · rank | 6 (3–8) | ✗ | 28 · 1.03 · 33 | 563 · ∞ · 17 | 1 861 · 13.90 · 60 | 654 · 2.07 · 43 | 5.67 / 1.03 | 777 | 38 | 516 / 577 | 800 | 42.4 / **39.7 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | 146 · 1.24 · 561 · -36 % | — |
| w|9|152 | w9152 · G1 | 4 · rank | 6 (3–8) | M | 188 · 1.30 · 29 | 629 · ∞ · 19 | 1 718 · 7.34 · 58 | 625 · 2.09 · 42 | 3.58 / 1.30 | 790 | 37 | 482 / 542 | 800 | 44.8 / **41.9 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | -72 · 0.94 · 726 · -10 % | — |
| w|9|153 | w9153 · G1 | 4 · rank | 6 (3–8) | M | 211 · 1.32 · 32 | 494 · ∞ · 16 | 1 909 · 8.33 · 62 | 648 · 1.92 · 47 | 3.86 / 1.32 | 816 | 39 | 376 / 460 | 800 | 52.6 / **47.4 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | -266 · 0.77 · 693 · -11 % | — |
| w|9|154 | w9154 · G1 | 4 · rank | 6 (3–8) | M | 185 · 1.23 · 35 | 533 · ∞ · 15 | 1 709 · 4.95 · 64 | 1 184 · 5.94 · 43 | 4.04 / 1.23 | 903 | 39 | 528 / 619 | 800 | 48.6 / **44.3 %** | 0 (0.00 %) · 0 | 40 / 0 / 0 | 86 · 1.10 · 555 · -37 % | — |
| w|9|155 | w9155 · G1 | 4 · rank | 6 (3–8) | M | 320 · 1.66 · 27 | 706 · ∞ · 19 | 1 702 · 11.19 · 60 | 599 · 1.90 · 47 | 4.92 / 1.66 | 832 | 38 | 316 / 396 | 800 | 58.1 / **52.2 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | 200 · 1.24 · 693 · -29 % | — |
| w|9|156 | w9156 · G1 | 4 · rank | 6 (3–8) | M | 223 · 1.43 · 27 | 651 · ∞ · 20 | 1 665 · 5.22 · 60 | 830 · 2.85 · 44 | 3.17 / 1.43 | 842 | 38 | 314 / 382 | 800 | 59.0 / **53.9 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 374 · 1.64 · 555 · -37 % | — |
| w|9|157 | w9157 · G1 | 4 · rank | 6 (3–8) | M | 184 · 1.29 · 31 | 508 · ∞ · 16 | 1 910 · 9.26 · 60 | 550 · 1.87 · 42 | 4.14 / 1.29 | 788 | 37 | 407 / 468 | 800 | 48.8 / **45.4 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -118 · 0.90 · 693 · -11 % | — |
| w|9|158 | w9158 · G1 | 4 · rank | 6 (3–8) | ✗ | 20 · 1.03 · 28 | 637 · ∞ · 20 | 1 927 · 7.68 · 66 | 696 · 2.24 · 46 | 3.65 / 1.03 | 820 | 40 | 407 / 468 | 800 | 50.8 / **47.3 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -35 · 0.97 · 726 · -10 % | — |
| w|9|159 | w9159 · G1 | 4 · rank | 6 (3–8) | ✗ | 23 · 1.03 · 33 | 655 · ∞ · 16 | 1 655 · 4.73 · 65 | 501 · 1.70 · 46 | 2.49 / 1.03 | 709 | 40 | 474 / 483 | 800 | 40.5 / **40.1 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | 71 · 1.08 · 692 · -29 % | — |
| w|9|160 | w9160 · G1 | 4 · rank | 6 (3–8) | ✗ | 99 · 1.12 · 35 | 743 · ∞ · 20 | 1 967 · 10.05 · 62 | 794 · 2.40 · 46 | 4.52 / 1.12 | 901 | 41 | 501 / 563 | 800 | 50.0 / **46.8 %** | 0 (0.00 %) · 0 | 56 / 0 / 0 | -214 · 0.79 · 839 · -9 % | — |
| w|9|161 | w9161 · G1 | 4 · rank | 6 (3–8) | M | 276 · 1.43 · 31 | 626 · ∞ · 17 | 1 810 · 5.09 · 61 | 443 · 1.57 · 45 | 2.70 / 1.43 | 789 | 38 | 465 / 475 | 800 | 45.6 / **45.1 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 379 · 1.67 · 422 · -48 % | — |
| w|9|162 | w9162 · G1 | 4 · rank | 6 (3–8) | M | 193 · 1.24 · 36 | 705 · ∞ · 20 | 1 688 · 4.94 · 61 | 718 · 2.13 · 47 | 2.77 / 1.24 | 826 | 41 | 491 / 563 | 800 | 46.3 / **42.9 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | 106 · 1.12 · 726 · -28 % | — |
| w|9|163 | w9163 · G1 | 4 · rank | 6 (3–8) | M | 174 · 1.27 · 32 | 733 · ∞ · 22 | 1 642 · 4.79 · 63 | 938 · 2.88 · 45 | 2.98 / 1.27 | 872 | 40 | 465 / 549 | 800 | 50.4 / **45.9 %** | 0 (0.00 %) · 0 | 40 / 0 / 0 | 263 · 1.32 · 546 · -14 % | — |
| w|9|164 | w9164 · G1 | 4 · rank | 6 (3–8) | ✗ | 24 · 1.03 · 34 | 572 · ∞ · 17 | 1 447 · 3.49 · 61 | 861 · 2.94 · 45 | 2.49 / 1.03 | 726 | 39 | 531 / 553 | 800 | 39.0 / **38.1 %** | 0 (0.00 %) · 0 | 37 / 0 / 0 | -212 · 0.82 · 827 · -9 % | — |
| w|9|165 | w9165 · G1 | 4 · rank | 6 (3–8) | M | 382 · 1.57 · 35 | 626 · ∞ · 15 | 1 672 · 6.63 · 57 | 724 · 2.27 · 47 | 3.49 / 1.57 | 851 | 38 | 465 / 549 | 800 | 49.2 / **44.9 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | -337 · 0.74 · 821 · -9 % | — |
| w|9|166 | w9166 · G1 | 4 · rank | 6 (3–8) | M | 233 · 1.36 · 32 | 660 · ∞ · 18 | 1 594 · 3.81 · 66 | 826 · 2.86 · 43 | 2.67 / 1.36 | 828 | 40 | 362 / 423 | 800 | 54.3 / **50.3 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 241 · 1.30 · 693 · -29 % | — |
| w|9|167 | w9167 · G1 | 4 · rank | 6 (3–8) | ✗ | 12 · 1.01 · 32 | 707 · ∞ · 20 | 1 878 · 8.53 · 64 | 786 · 2.36 · 48 | 3.97 / 1.01 | 845 | 41 | 501 / 563 | 800 | 46.9 / **43.9 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | -357 · 0.72 · 827 · -9 % | — |
| w|9|168 | w9168 · G1 | 4 · rank | 6 (3–8) | M | 344 · 1.53 · 31 | 499 · ∞ · 16 | 1 891 · 7.37 · 63 | 830 · 2.63 · 48 | 3.84 / 1.53 | 891 | 40 | 465 / 469 | 800 | 51.5 / **51.3 %** | 0 (0.00 %) · 0 | 51 / 0 / 0 | 100 · 1.11 · 561 · -36 % | — |
| w|9|169 | w9169 · G1 | 4 · rank | 6 (3–8) | ✗ | 134 · 1.17 · 34 | 659 · ∞ · 18 | 2 104 · 14.35 · 65 | 532 · 1.76 · 44 | 5.76 / 1.17 | 857 | 40 | 472 / 563 | 800 | 49.2 / **44.5 %** | 0 (0.00 %) · 0 | 43 / 0 / 0 | 121 · 1.14 · 549 · -13 % | — |
| w|9|170 | w9170 · G1 | 4 · rank | 6 (3–8) | ✗ | 87 · 1.10 · 36 | 647 · ∞ · 17 | 2 153 · 16.97 · 65 | 811 · 2.54 · 48 | 6.87 / 1.10 | 924 | 42 | 506 / 577 | 800 | 51.0 / **47.3 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | -57 · 0.94 · 827 · -25 % | — |
| w|9|171 | w9171 · G1 | 4 · rank | 6 (3–8) | M | 365 · 1.74 · 30 | 660 · ∞ · 18 | 1 802 · 11.42 · 58 | 717 · 2.21 · 46 | 5.12 / 1.74 | 886 | 38 | 322 / 389 | 800 | 61.3 / **56.1 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | 253 · 1.36 · 557 · -36 % | — |
| w|9|172 | w9172 · G1 | 4 · rank | 6 (3–8) | ✗ | 63 · 1.08 · 33 | 644 · ∞ · 19 | 2 132 · 6.97 · 68 | 792 · 2.61 · 44 | 3.55 / 1.08 | 908 | 41 | 545 / 606 | 800 | 48.0 / **45.1 %** | 0 (0.00 %) · 0 | 36 / 0 / 0 | -79 · 0.92 · 827 · -9 % | — |
| w|9|173 | w9173 · G1 | 4 · rank | 6 (3–8) | M | 308 · 1.63 · 30 | 644 · ∞ · 19 | 1 965 · 8.41 · 62 | 688 · 2.34 · 44 | 4.12 / 1.63 | 901 | 39 | 305 / 419 | 800 | 63.9 / **55.1 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -69 · 0.93 · 827 · -9 % | — |
| w|9|174 | w9174 · G1 | 4 · rank | 6 (3–8) | M | 169 · 1.26 · 31 | 488 · ∞ · 15 | 1 424 · 4.27 · 59 | 796 · 2.60 · 44 | 2.71 / 1.26 | 719 | 37 | 465 / 549 | 800 | 41.6 / **37.9 %** | 0 (0.00 %) · 0 | 38 / 0 / 0 | -84 · 0.92 · 567 · -13 % | — |
| w|9|175 | w9175 · G1 | 4 · rank | 6 (3–8) | M | 214 · 1.33 · 31 | 749 · ∞ · 22 | 1 802 · 5.84 · 61 | 823 · 2.29 · 50 | 3.15 / 1.33 | 897 | 41 | 465 / 549 | 800 | 51.9 / **47.3 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | -107 · 0.88 · 706 · -10 % | — |
| w|9|176 | w9176 · G1 | 4 · rank | 6 (3–8) | ✗ | 90 · 1.11 · 33 | 565 · ∞ · 17 | 2 144 · 11.62 · 64 | 481 · 1.56 · 49 | 4.77 / 1.11 | 820 | 41 | 507 / 528 | 800 | 45.2 / **44.2 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -179 · 0.85 · 726 · -10 % | — |
| w|9|177 | w9177 · G1 | 4 · rank | 6 (3–8) | A | 165 · 1.25 · 31 | 575 · ∞ · 17 | 1 882 · 16.05 · 57 | 366 · 1.47 · 46 | 6.26 / 1.25 | 747 | 38 | 313 / 358 | 800 | 52.4 / **49.3 %** | 0 (0.00 %) · 0 | 58 / 0 / 0 | 117 · 1.14 · 726 · -10 % | — |
| w|9|178 | w9178 · G1 | 4 · rank | 6 (3–8) | M | 301 · 1.46 · 32 | 626 · ∞ · 18 | 2 027 · 7.52 · 70 | 575 · 1.88 · 47 | 3.62 / 1.46 | 882 | 42 | 465 / 556 | 800 | 51.0 / **46.2 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 49 · 1.06 · 726 · -10 % | — |
| w|9|179 | w9179 · G1 | 4 · rank | 6 (3–8) | M | 256 · 1.39 · 32 | 581 · ∞ · 17 | 1 863 · 13.54 · 58 | 687 · 2.33 · 45 | 5.75 / 1.39 | 847 | 38 | 410 / 470 | 800 | 52.3 / **48.6 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 25 · 1.02 · 592 · -13 % | — |
| w|9|180 | w9180 · G1 | 4 · rank | 6 (3–8) | M | 225 · 1.28 · 35 | 525 · ∞ · 16 | 1 778 · 5.69 · 58 | 867 · 2.95 · 44 | 3.31 / 1.28 | 849 | 38 | 472 / 484 | 800 | 48.7 / **48.0 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | 123 · 1.17 · 567 · -36 % | — |
| w|9|181 | w9181 · G1 | 4 · rank | 6 (3–8) | ✗ | 79 · 1.10 · 35 | 609 · ∞ · 19 | 1 850 · 11.07 · 59 | 780 · 2.51 · 43 | 4.89 / 1.10 | 829 | 39 | 501 / 563 | 800 | 46.0 / **43.1 %** | 0 (0.00 %) · 0 | 54 / 0 / 0 | -140 · 0.87 · 787 · -9 % | — |
| w|9|182 | w9182 · G1 | 4 · rank | 6 (3–8) | M | 260 · 1.40 · 31 | 633 · ∞ · 17 | 2 407 · 24.52 · 68 | 1 003 · 3.30 · 43 | 9.74 / 1.40 | 1 076 | 40 | 362 / 423 | 800 | 70.6 / **65.4 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -178 · 0.84 · 687 · -11 % | — |
| w|9|183 | w9183 · G1 | 4 · rank | 6 (3–8) | ✗ | 52 · 1.06 · 33 | 499 · ∞ · 16 | 2 002 · 7.74 · 68 | 633 · 2.10 · 44 | 3.64 / 1.06 | 797 | 40 | 486 / 577 | 800 | 45.0 / **40.8 %** | 0 (0.00 %) · 0 | 46 / 0 / 0 | 164 · 1.18 · 693 · -11 % | — |
| w|9|184 | w9184 · G1 | 4 · rank | 6 (3–8) | M | 192 · 1.24 · 36 | 624 · ∞ · 15 | 2 190 · 25.54 · 59 | 672 · 2.21 · 43 | 9.66 / 1.24 | 920 | 38 | 472 / 563 | 800 | 52.7 / **47.7 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | -71 · 0.93 · 693 · -11 % | — |
| w|9|185 | w9185 · G1 | 4 · rank | 6 (3–8) | M | 240 · 1.49 · 29 | 712 · ∞ · 21 | 1 715 · 6.75 · 58 | 807 · 2.86 · 44 | 3.70 / 1.49 | 869 | 38 | 312 / 389 | 800 | 61.0 / **55.0 %** | 0 (0.00 %) · 0 | 44 / 0 / 0 | -89 · 0.91 · 561 · -13 % | — |
| w|9|186 | w9186 · G1 | 4 · rank | 6 (3–8) | M | 380 · 1.77 · 32 | 380 · ∞ · 14 | 1 851 · 5.00 · 68 | 775 · 2.38 · 46 | 3.05 / 1.77 | 847 | 40 | 312 / 419 | 800 | 59.4 / **51.7 %** | 0 (0.00 %) · 0 | 41 / 0 / 0 | -9 · 0.99 · 827 · -25 % | — |
| w|9|187 | w9187 · G1 | 4 · rank | 6 (3–8) | ✗ | 51 · 1.06 · 32 | 763 · ∞ · 20 | 1 990 · 8.71 · 61 | 538 · 1.86 · 40 | 3.88 / 1.06 | 836 | 38 | 528 / 535 | 800 | 45.0 / **44.7 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | -113 · 0.90 · 838 · -9 % | — |
| w|9|188 | w9188 · G1 | 4 · rank | 6 (3–8) | M | 244 · 1.39 · 30 | 584 · ∞ · 18 | 2 098 · 9.65 · 64 | 728 · 2.06 · 47 | 4.36 / 1.39 | 914 | 40 | 327 / 387 | 800 | 62.8 / **58.0 %** | 0 (0.00 %) · 0 | 48 / 0 / 0 | -34 · 0.97 · 737 · -10 % | — |
| w|9|189 | w9189 · G1 | 4 · rank | 6 (3–8) | M | 200 · 1.31 · 31 | 617 · ∞ · 19 | 1 781 · 5.48 · 63 | 613 · 2.20 · 39 | 2.99 / 1.31 | 803 | 38 | 465 / 479 | 800 | 46.4 / **45.7 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | -113 · 0.89 · 555 · -13 % | — |
| w|9|190 | w9190 · G1 | 4 · rank | 6 (3–8) | ✗ | 123 · 1.15 · 34 | 580 · ∞ · 18 | 1 726 · 6.93 · 61 | 797 · 2.80 · 42 | 3.63 / 1.15 | 807 | 39 | 489 / 550 | 800 | 45.4 / **42.5 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | 261 · 1.37 · 555 · -37 % | — |
| w|9|191 | w9191 · G1 | 4 · rank | 6 (3–8) | M | 249 · 1.39 · 31 | 602 · ∞ · 15 | 1 773 · 5.60 · 61 | 908 · 2.74 · 43 | 3.24 / 1.39 | 883 | 38 | 347 / 419 | 800 | 59.1 / **53.9 %** | 0 (0.00 %) · 0 | 39 / 0 / 0 | 378 · 1.72 · 555 · -37 % | — |
| w|9|192 | w9192 · G1 | 4 · rank | 6 (3–8) | ✗ | 30 · 1.04 · 34 | 725 · ∞ · 20 | 1 898 · 5.46 · 62 | 371 · 1.47 · 45 | 2.65 / 1.04 | 756 | 40 | 506 / 577 | 800 | 41.7 / **38.7 %** | 0 (0.00 %) · 0 | 51 / 0 / 0 | 64 · 1.07 · 737 · -28 % | — |
| w|9|193 | w9193 · G1 | 4 · rank | 6 (3–8) | ✗ | 132 · 1.19 · 32 | 655 · ∞ · 19 | 1 750 · 5.14 · 60 | 894 · 2.87 · 47 | 3.07 / 1.19 | 858 | 40 | 394 / 415 | 800 | 54.0 / **52.6 %** | 0 (0.00 %) · 0 | 38 / 0 / 0 | 93 · 1.11 · 572 · -13 % | — |
| w|9|194 | w9194 · G1 | 4 · rank | 6 (3–8) | ✗ | 40 · 1.06 · 29 | 686 · ∞ · 17 | 1 924 · 10.11 · 60 | 504 · 1.78 · 45 | 4.32 / 1.06 | 789 | 38 | 386 / 444 | 800 | 50.2 / **46.7 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | -63 · 0.94 · 827 · -25 % | — |
| w|9|195 | w9195 · G1 | 4 · rank | 6 (3–8) | ✗ | 94 · 1.12 · 35 | 583 · ∞ · 14 | 1 619 · 5.16 · 59 | 930 · 3.50 · 44 | 3.26 / 1.12 | 807 | 38 | 548 / 619 | 800 | 42.6 / **39.6 %** | 0 (0.00 %) · 0 | 49 / 0 / 0 | -81 · 0.91 · 692 · -11 % | — |
| w|9|196 | w9196 · G1 | 4 · rank | 6 (3–8) | ✗ | 109 · 1.13 · 34 | 703 · ∞ · 22 | 1 926 · 7.56 · 62 | 876 · 3.30 · 43 | 4.00 / 1.13 | 903 | 40 | 472 / 519 | 800 | 51.8 / **49.1 %** | 0 (0.00 %) · 0 | 47 / 0 / 0 | -255 · 0.80 · 827 · -9 % | — |
| w|9|197 | w9197 · G1 | 4 · rank | 6 (3–8) | ✗ | 61 · 1.08 · 33 | 535 · ∞ · 17 | 1 933 · 17.56 · 57 | 580 · 1.91 · 46 | 6.85 / 1.08 | 778 | 38 | 472 / 529 | 800 | 44.6 / **41.9 %** | 0 (0.00 %) · 0 | 42 / 0 / 0 | -310 · 0.73 · 693 · -11 % | — |
| w|9|198 | w9198 · G1 | 4 · rank | 6 (3–8) | M | 209 · 1.26 · 35 | 611 · ∞ · 19 | 1 738 · 4.84 · 61 | 455 · 1.72 · 43 | 2.61 / 1.26 | 753 | 40 | 501 / 563 | 800 | 41.8 / **39.1 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 215 · 1.30 · 555 · -37 % | — |
| w|9|199 | w9199 · G1 | 4 · rank | 6 (3–8) | M | 242 · 1.37 · 31 | 650 · ∞ · 19 | 1 646 · 3.86 · 65 | 566 · 1.72 · 49 | 2.32 / 1.37 | 776 | 41 | 365 / 425 | 800 | 50.8 / **47.0 %** | 0 (0.00 %) · 0 | 45 / 0 / 0 | 12 · 1.01 · 827 · -9 % | — |
| w|9|999 | w9999 · G1 | 4 · rank | 6 (3–8) | M | 218 · 1.27 · 36 | 869 · ∞ · 24 | 1 929 · 5.19 · 73 | 806 · 2.05 · 57 | 2.84 / 1.27 | 956 | 48 | 472 / 563 | 800 | 54.8 / **49.6 %** | 0 (0.00 %) · 0 | 73 / 0 / 0 | 327 · 1.37 · 561 · -36 % | — |

## По сторонам

| цепочка | сторона | PF 22 / 23 / 24 / 25 | PF ср / мин | USDT/год | N/год | DD закр. / экв. | K2′ стороны | плечо мед. | ликв. IS N (доля) · Σ | 2026: Σ · PF · N |
|---|---|---|---|---:|---:|---|---:|---:|---|---|
| op|K1 | лонг | 1.67 / 1.64 / 2.66 / 1.61 | 1.89 / 1.61 | 1 899 | 137 | 942 / 1 063 | 42.0 % | 5 | 1 (0.18 %) · -401 | -654 · 0.67 · 70 |
| op|K1 | шорт | 1.22 / 1.15 / 1.94 / 1.85 | 1.54 / 1.15 | 930 | 90 | 1 015 / 1 148 | 19.4 % | 5 | 0 (0.00 %) · 0 | 792 · 1.65 · 107 |
| op|N1 | лонг | 1.69 / 1.69 / 3.80 / 1.96 | 2.29 / 1.69 | 1 755 | 68 | 1 102 / 1 424 | 37.0 % | 7 | 0 (0.00 %) · 0 | -737 · 0.62 · 35 |
| op|N1 | шорт | 1.49 / 2.31 / 1.94 / 2.10 | 1.96 / 1.49 | 1 096 | 48 | 620 / 881 | 29.9 % | 7 | 0 (0.00 %) · 0 | 998 · 1.84 · 60 |
| op|N1b | лонг | 1.76 / 1.70 / 3.47 / 2.01 | 2.23 / 1.70 | 1 068 | 66 | 465 / 679 | 49.5 % | 7 | 0 (0.00 %) · 0 | -278 · 0.76 · 38 |
| op|N1b | шорт | 1.55 / 2.16 / 1.78 / 1.82 | 1.83 / 1.55 | 640 | 50 | 401 / 498 | 35.6 % | 7 | 0 (0.00 %) · 0 | 715 · 1.83 · 65 |
| w|0|999 | лонг | 1.63 / 2.61 / 2.48 / 2.04 | 2.19 / 1.63 | 1 654 | 102 | 902 / 1 063 | 36.5 % | 5 | 1 (0.25 %) · -401 | -219 · 0.85 · 58 |
| w|0|999 | шорт | 1.17 / 1.43 / 2.45 / 2.16 | 1.80 / 1.17 | 881 | 67 | 1 038 / 1 118 | 18.6 % | 5 | 0 (0.00 %) · 0 | 692 · 1.80 · 78 |
| w|1|999 | лонг | 1.42 / 3.96 / 2.64 / 1.68 | 2.42 / 1.42 | 1 384 | 86 | 910 / 1 063 | 30.6 % | 5 | 1 (0.29 %) · -401 | -387 · 0.73 · 51 |
| w|1|999 | шорт | 1.67 / 1.64 / 3.26 / 3.83 | 2.60 / 1.64 | 1 068 | 52 | 645 / 728 | 27.0 % | 5 | 0 (0.00 %) · 0 | 337 · 1.40 · 65 |
| w|2|999 | лонг | 1.25 / 4.38 / 2.73 / 1.75 | 2.53 / 1.25 | 1 134 | 70 | 993 / 1 123 | 24.4 % | 5 | 1 (0.36 %) · -401 | -391 · 0.70 · 46 |
| w|2|999 | шорт | 1.80 / 1.59 / 4.31 / 9.41 | 4.28 / 1.59 | 964 | 40 | 508 / 579 | 26.3 % | 5 | 0 (0.00 %) · 0 | 673 · 2.68 · 50 |
| w|3|999 | лонг | 1.78 / 4.20 / 2.49 / 1.22 | 2.42 / 1.22 | 819 | 49 | 797 / 1 063 | 18.1 % | 5 | 0 (0.00 %) · 0 | -259 · 0.74 · 34 |
| w|3|999 | шорт | 2.23 / 1.11 / 24.15 / 6.83 | 8.58 / 1.11 | 649 | 23 | 425 / 495 | 19.1 % | 5 | 0 (0.00 %) · 0 | 456 · 2.30 · 32 |
| w|4|999 | лонг | 1.21 / 3.76 / 3.12 / 2.08 | 2.54 / 1.21 | 692 | 36 | 797 / 1 063 | 15.3 % | 5 | 0 (0.00 %) · 0 | -186 · 0.72 · 20 |
| w|4|999 | шорт | 0.48 / 1.07 / 89.50 / 3.42 | 23.62 / 0.48 | 335 | 12 | 318 / 367 | 15.0 % | 5 | 0 (0.00 %) · 0 | 26 · 1.22 · 10 |
| w|5|999 | лонг | 1.44 / 3.99 / 3.38 / 2.01 | 2.70 / 1.44 | 1 360 | 48 | 1 022 / 1 150 | 33.2 % | 7 | 0 (0.00 %) · 0 | -525 · 0.65 · 27 |
| w|5|999 | шорт | 1.25 / 3.54 / 3.48 / 1.81 | 2.52 / 1.25 | 820 | 34 | 732 / 892 | 22.3 % | 7 | 0 (0.00 %) · 0 | 935 · 2.19 · 45 |
| w|6|0 | лонг | 0.91 / ∞ / 3.00 / 1.50 | 1.80 / 0.91 | 646 | 29 | 1 098 / 1 226 | 14.9 % | 6 | 0 (0.00 %) · 0 | -851 · 0.42 · 19 |
| w|6|0 | шорт | 1.27 / ∞ / 21.33 / 3.03 | 8.54 / 1.27 | 475 | 12 | 283 / 342 | 23.9 % | 6 | 0 (0.00 %) · 0 | 600 · 8.00 · 18 |
| w|6|1 | лонг | 1.18 / ∞ / 3.19 / 2.03 | 2.14 / 1.18 | 868 | 29 | 819 / 947 | 23.5 % | 6 | 0 (0.00 %) · 0 | -815 · 0.43 · 18 |
| w|6|1 | шорт | 1.00 / ∞ / 196.76 / 3.26 | 67.01 / 1.00 | 548 | 14 | 289 / 441 | 25.1 % | 6 | 0 (0.00 %) · 0 | 524 · 7.11 · 16 |
| w|6|2 | лонг | 0.73 / ∞ / 3.57 / 2.73 | 2.34 / 0.73 | 688 | 28 | 1 126 / 1 330 | 14.8 % | 6 | 0 (0.00 %) · 0 | -772 · 0.47 · 19 |
| w|6|2 | шорт | 1.91 / ∞ / 17.47 / 2.62 | 7.33 / 1.91 | 433 | 11 | 283 / 344 | 21.8 % | 6 | 0 (0.00 %) · 0 | 678 · 8.91 · 18 |
| w|6|3 | лонг | 1.42 / ∞ / 7.63 / 1.18 | 3.41 / 1.18 | 830 | 27 | 753 / 881 | 23.3 % | 6 | 0 (0.00 %) · 0 | -335 · 0.68 · 19 |
| w|6|3 | шорт | 104.80 / ∞ / 16.55 / 3.60 | 41.65 / 3.60 | 538 | 12 | 213 / 445 | 24.6 % | 6 | 0 (0.00 %) · 0 | 664 · 3.36 · 21 |
| w|6|4 | лонг | 1.03 / ∞ / 6.87 / 1.23 | 3.04 / 1.03 | 804 | 26 | 1 046 / 1 053 | 20.6 % | 6 | 0 (0.00 %) · 0 | -395 · 0.62 · 18 |
| w|6|4 | шорт | ∞ / ∞ / 180.16 / 2.92 | 91.54 / 2.92 | 688 | 14 | 213 / 471 | 30.7 % | 6 | 0 (0.00 %) · 0 | 618 · 8.21 · 17 |
| w|6|5 | лонг | 1.07 / ∞ / 4.54 / 2.86 | 2.82 / 1.07 | 887 | 28 | 1 040 / 1 168 | 21.5 % | 6 | 0 (0.00 %) · 0 | -508 · 0.59 · 19 |
| w|6|5 | шорт | 1.97 / ∞ / 17.54 / 45.62 | 21.71 / 1.97 | 478 | 12 | 283 / 344 | 26.7 % | 6 | 0 (0.00 %) · 0 | 505 · 6.89 · 14 |
| w|6|6 | лонг | 0.93 / ∞ / 2.97 / 2.25 | 2.05 / 0.93 | 732 | 28 | 1 106 / 1 234 | 17.1 % | 6 | 0 (0.00 %) · 0 | -592 · 0.52 · 19 |
| w|6|6 | шорт | ∞ / ∞ / 168.03 / 3.33 | 85.68 / 3.33 | 664 | 14 | 213 / 314 | 43.5 % | 6 | 0 (0.00 %) · 0 | 839 · 17.05 · 18 |
| w|6|7 | лонг | 1.11 / ∞ / 4.20 / 1.14 | 2.15 / 1.11 | 652 | 27 | 1 040 / 1 202 | 15.5 % | 6 | 0 (0.00 %) · 0 | -660 · 0.47 · 17 |
| w|6|7 | шорт | 1.27 / ∞ / 18.71 / 3.72 | 7.90 / 1.27 | 449 | 12 | 283 / 342 | 28.3 % | 6 | 0 (0.00 %) · 0 | 427 · 2.52 · 17 |
| w|6|8 | лонг | 1.18 / ∞ / 4.07 / 4.82 | 3.35 / 1.18 | 926 | 27 | 852 / 859 | 26.3 % | 6 | 0 (0.00 %) · 0 | -1 004 · 0.40 · 22 |
| w|6|8 | шорт | 2.42 / ∞ / 22.61 / 3.65 | 9.56 / 2.42 | 542 | 12 | 283 / 342 | 27.3 % | 6 | 0 (0.00 %) · 0 | 908 · 28.12 · 17 |
| w|6|9 | лонг | 1.04 / ∞ / 3.36 / 2.62 | 2.34 / 1.04 | 811 | 28 | 1 115 / 1 267 | 18.7 % | 6 | 0 (0.00 %) · 0 | -243 · 0.76 · 19 |
| w|6|9 | шорт | 1.27 / ∞ / 21.01 / 2.94 | 8.40 / 1.27 | 479 | 13 | 283 / 342 | 30.2 % | 7 | 0 (0.00 %) · 0 | 688 · 14.16 · 18 |
| w|6|10 | лонг | 1.22 / ∞ / 4.41 / 2.44 | 2.69 / 1.22 | 920 | 29 | 763 / 891 | 25.7 % | 6 | 0 (0.00 %) · 0 | -159 · 0.79 · 15 |
| w|6|10 | шорт | 2.49 / ∞ / 20.49 / 2.87 | 8.62 / 2.49 | 516 | 13 | 283 / 342 | 26.0 % | 6 | 0 (0.00 %) · 0 | 512 · 2.82 · 20 |
| w|6|11 | лонг | 1.25 / ∞ / 3.06 / 0.98 | 1.76 / 0.98 | 672 | 29 | 837 / 965 | 18.0 % | 6 | 0 (0.00 %) · 0 | -508 · 0.58 · 19 |
| w|6|11 | шорт | 1.57 / ∞ / 129.61 / 3.38 | 44.85 / 1.57 | 461 | 13 | 289 / 441 | 24.5 % | 6 | 0 (0.00 %) · 0 | 408 · 2.22 · 20 |
| w|6|12 | лонг | 1.20 / ∞ / 3.04 / 1.98 | 2.07 / 1.20 | 710 | 28 | 792 / 938 | 19.3 % | 6 | 0 (0.00 %) · 0 | -548 · 0.56 · 19 |
| w|6|12 | шорт | 1.67 / ∞ / 142.49 / 3.05 | 49.07 / 1.67 | 491 | 12 | 283 / 342 | 24.8 % | 6 | 0 (0.00 %) · 0 | 684 · 3.76 · 21 |
| w|6|13 | лонг | 1.55 / ∞ / 2.51 / 1.35 | 1.80 / 1.35 | 683 | 28 | 844 / 851 | 19.0 % | 6 | 0 (0.00 %) · 0 | -1 049 · 0.37 · 19 |
| w|6|13 | шорт | 2.10 / ∞ / 19.33 / 59.27 | 26.90 / 2.10 | 576 | 13 | 289 / 441 | 29.0 % | 6 | 0 (0.00 %) · 0 | 732 · 22.85 · 17 |
| w|6|14 | лонг | 1.09 / ∞ / 6.62 / 2.29 | 3.34 / 1.09 | 904 | 28 | 1 051 / 1 215 | 20.4 % | 6 | 0 (0.00 %) · 0 | -548 · 0.53 · 17 |
| w|6|14 | шорт | 106.30 / ∞ / 164.10 / 3.12 | 91.17 / 3.12 | 632 | 13 | 196 / 388 | 37.7 % | 6 | 0 (0.00 %) · 0 | 946 · 29.25 · 18 |
| w|6|15 | лонг | 1.03 / ∞ / 4.10 / 1.40 | 2.18 / 1.03 | 734 | 28 | 1 032 / 1 159 | 17.8 % | 6 | 0 (0.00 %) · 0 | -298 · 0.71 · 19 |
| w|6|15 | шорт | 1.57 / ∞ / 17.82 / 53.08 | 24.15 / 1.57 | 513 | 13 | 289 / 441 | 25.9 % | 6 | 0 (0.00 %) · 0 | 741 · 23.14 · 16 |
| w|6|16 | лонг | 1.08 / ∞ / 9.01 / 1.58 | 3.89 / 1.08 | 960 | 30 | 1 098 / 1 226 | 22.6 % | 6 | 0 (0.00 %) · 0 | -131 · 0.83 · 16 |
| w|6|16 | шорт | ∞ / ∞ / 119.38 / 3.00 | 61.19 / 3.00 | 559 | 11 | 213 / 414 | 32.4 % | 6 | 0 (0.00 %) · 0 | 492 · 2.75 · 18 |
| w|6|17 | лонг | 1.02 / ∞ / 4.75 / 1.21 | 2.33 / 1.02 | 689 | 30 | 1 103 / 1 110 | 17.2 % | 6 | 0 (0.00 %) · 0 | -794 · 0.43 · 19 |
| w|6|17 | шорт | 2.14 / ∞ / 16.45 / 2.95 | 7.18 / 2.14 | 478 | 12 | 283 / 344 | 24.0 % | 7 | 0 (0.00 %) · 0 | 428 · 2.52 · 17 |
| w|6|18 | лонг | 1.12 / ∞ / 3.81 / 1.58 | 2.17 / 1.12 | 732 | 28 | 1 121 / 1 140 | 17.9 % | 6 | 0 (0.00 %) · 0 | -960 · 0.36 · 19 |
| w|6|18 | шорт | 1.00 / ∞ / 17.01 / 1.97 | 6.66 / 1.00 | 355 | 12 | 289 / 441 | 21.1 % | 6 | 0 (0.00 %) · 0 | 680 · 3.03 · 24 |
| w|6|19 | лонг | 1.06 / ∞ / 7.71 / 1.06 | 3.28 / 1.06 | 691 | 27 | 862 / 906 | 19.1 % | 6 | 0 (0.00 %) · 0 | -746 · 0.50 · 22 |
| w|6|19 | шорт | 1.24 / ∞ / 134.33 / 3.51 | 46.36 / 1.24 | 442 | 12 | 289 / 441 | 20.2 % | 6 | 0 (0.00 %) · 0 | 575 · 3.31 · 16 |
| w|6|20 | лонг | 1.00 / ∞ / 4.48 / 1.77 | 2.42 / 1.00 | 770 | 29 | 1 097 / 1 224 | 18.1 % | 6 | 0 (0.00 %) · 0 | -212 · 0.73 · 16 |
| w|6|20 | шорт | 2.21 / ∞ / 16.35 / 3.40 | 7.32 / 2.21 | 484 | 13 | 283 / 384 | 27.4 % | 6 | 0 (0.00 %) · 0 | 293 · 2.04 · 16 |
| w|6|21 | лонг | 1.04 / ∞ / 6.75 / 1.44 | 3.08 / 1.04 | 735 | 27 | 1 040 / 1 168 | 17.8 % | 6 | 0 (0.00 %) · 0 | -660 · 0.47 · 17 |
| w|6|21 | шорт | 2.21 / ∞ / 17.40 / 52.54 | 24.05 / 2.21 | 554 | 12 | 283 / 342 | 35.0 % | 6 | 0 (0.00 %) · 0 | 510 · 2.53 · 19 |
| w|6|22 | лонг | 0.94 / ∞ / 5.21 / 2.62 | 2.92 / 0.94 | 923 | 29 | 1 031 / 1 158 | 22.4 % | 6 | 0 (0.00 %) · 0 | -431 · 0.62 · 19 |
| w|6|22 | шорт | 2.01 / ∞ / 18.32 / 3.45 | 7.92 / 2.01 | 512 | 14 | 283 / 433 | 23.6 % | 6 | 0 (0.00 %) · 0 | 815 · ∞ · 19 |
| w|6|23 | лонг | 1.36 / ∞ / 2.98 / 4.14 | 2.83 / 1.36 | 965 | 30 | 828 / 955 | 26.0 % | 6 | 0 (0.00 %) · 0 | -928 · 0.38 · 18 |
| w|6|23 | шорт | 2.11 / ∞ / 18.14 / 3.36 | 7.87 / 2.11 | 486 | 12 | 283 / 344 | 24.4 % | 6 | 0 (0.00 %) · 0 | 502 · 2.78 · 19 |
| w|6|24 | лонг | 1.41 / ∞ / 2.63 / 1.86 | 1.97 / 1.41 | 756 | 28 | 763 / 891 | 21.1 % | 6 | 0 (0.00 %) · 0 | -972 · 0.33 · 16 |
| w|6|24 | шорт | 2.01 / ∞ / 19.95 / 3.26 | 8.41 / 2.01 | 548 | 14 | 283 / 344 | 34.5 % | 6 | 0 (0.00 %) · 0 | 825 · 10.62 · 21 |
| w|6|25 | лонг | 0.82 / ∞ / 2.93 / 3.46 | 2.40 / 0.82 | 756 | 28 | 1 040 / 1 168 | 18.3 % | 6 | 0 (0.00 %) · 0 | -314 · 0.69 · 17 |
| w|6|25 | шорт | 2.42 / ∞ / 21.21 / 2.96 | 8.86 / 2.42 | 507 | 12 | 283 / 344 | 30.0 % | 6 | 0 (0.00 %) · 0 | 640 · 3.27 · 19 |
| w|6|26 | лонг | 0.85 / ∞ / 3.14 / 4.05 | 2.68 / 0.85 | 865 | 30 | 1 097 / 1 224 | 20.4 % | 6 | 0 (0.00 %) · 0 | -549 · 0.56 · 18 |
| w|6|26 | шорт | 1.87 / ∞ / 145.84 / 3.52 | 50.41 / 1.87 | 522 | 12 | 289 / 441 | 23.9 % | 6 | 0 (0.00 %) · 0 | 739 · 9.62 · 21 |
| w|6|27 | лонг | 0.93 / ∞ / 7.19 / 2.78 | 3.63 / 0.93 | 879 | 29 | 1 115 / 1 267 | 20.3 % | 6 | 0 (0.00 %) · 0 | -794 · 0.43 · 19 |
| w|6|27 | шорт | 79.39 / ∞ / 15.46 / 3.05 | 32.63 / 3.05 | 476 | 11 | 230 / 344 | 23.9 % | 6 | 0 (0.00 %) · 0 | 922 · 11.75 · 20 |
| w|6|28 | лонг | 0.79 / ∞ / 4.48 / 1.40 | 2.22 / 0.79 | 668 | 29 | 1 076 / 1 101 | 16.7 % | 6 | 0 (0.00 %) · 0 | -577 · 0.52 · 19 |
| w|6|28 | шорт | 106.30 / ∞ / 17.27 / 4.15 | 42.57 / 4.15 | 588 | 12 | 213 / 344 | 29.5 % | 6 | 0 (0.00 %) · 0 | 515 · 2.83 · 18 |
| w|6|29 | лонг | 1.07 / ∞ / 4.42 / 1.60 | 2.36 / 1.07 | 692 | 27 | 1 098 / 1 226 | 16.3 % | 6 | 0 (0.00 %) · 0 | -459 · 0.56 · 17 |
| w|6|29 | шорт | 1.85 / ∞ / 148.27 / 47.09 | 65.74 / 1.85 | 535 | 12 | 283 / 342 | 31.7 % | 6 | 0 (0.00 %) · 0 | 439 · 2.77 · 16 |
| w|6|30 | лонг | 0.89 / ∞ / 3.89 / 2.12 | 2.30 / 0.89 | 770 | 28 | 1 040 / 1 168 | 18.6 % | 6 | 0 (0.00 %) · 0 | -873 · 0.39 · 20 |
| w|6|30 | шорт | 1.57 / ∞ / 23.07 / 47.13 | 23.92 / 1.57 | 512 | 12 | 289 / 441 | 27.2 % | 6 | 0 (0.00 %) · 0 | 412 · 2.23 · 17 |
| w|6|31 | лонг | 0.87 / ∞ / 2.90 / 1.38 | 1.72 / 0.87 | 537 | 27 | 1 121 / 1 128 | 13.2 % | 6 | 0 (0.00 %) · 0 | -727 · 0.50 · 21 |
| w|6|31 | шорт | 2.14 / ∞ / 16.68 / 3.30 | 7.37 / 2.14 | 463 | 12 | 283 / 344 | 23.3 % | 6 | 0 (0.00 %) · 0 | 434 · 2.30 · 20 |
| w|6|32 | лонг | 0.78 / ∞ / 3.23 / 1.58 | 1.86 / 0.78 | 635 | 28 | 1 113 / 1 132 | 15.2 % | 6 | 0 (0.00 %) · 0 | -928 · 0.36 · 18 |
| w|6|32 | шорт | 2.12 / ∞ / 17.16 / 4.17 | 7.82 / 2.12 | 537 | 14 | 283 / 344 | 33.8 % | 6 | 0 (0.00 %) · 0 | 516 · 2.54 · 19 |
| w|6|33 | лонг | 0.92 / ∞ / 4.42 / 2.04 | 2.46 / 0.92 | 804 | 28 | 1 031 / 1 158 | 19.5 % | 6 | 0 (0.00 %) · 0 | -837 · 0.44 · 20 |
| w|6|33 | шорт | 2.11 / ∞ / 171.55 / 3.42 | 59.03 / 2.11 | 591 | 14 | 283 / 342 | 37.3 % | 6 | 0 (0.00 %) · 0 | 567 · 7.62 · 16 |
| w|6|34 | лонг | 0.88 / ∞ / 4.64 / 1.86 | 2.46 / 0.88 | 798 | 27 | 1 084 / 1 127 | 18.3 % | 6 | 0 (0.00 %) · 0 | -835 · 0.41 · 18 |
| w|6|34 | шорт | 1.51 / ∞ / ∞ / 3.14 | 2.32 / 1.51 | 474 | 12 | 289 / 441 | 21.7 % | 6 | 0 (0.00 %) · 0 | 607 · 12.62 · 17 |
| w|6|35 | лонг | 1.00 / ∞ / 4.28 / 1.94 | 2.41 / 1.00 | 795 | 28 | 1 032 / 1 159 | 19.3 % | 6 | 0 (0.00 %) · 0 | -767 · 0.49 · 21 |
| w|6|35 | шорт | 2.31 / ∞ / ∞ / 4.19 | 3.25 / 2.31 | 610 | 14 | 283 / 342 | 30.7 % | 6 | 0 (0.00 %) · 0 | 295 · 1.88 · 18 |
| w|6|36 | лонг | 1.00 / ∞ / 2.52 / 4.65 | 2.72 / 1.00 | 748 | 28 | 837 / 965 | 20.1 % | 6 | 0 (0.00 %) · 0 | -464 · 0.60 · 18 |
| w|6|36 | шорт | 1.51 / ∞ / 18.25 / 3.48 | 7.75 / 1.51 | 469 | 12 | 289 / 441 | 24.9 % | 6 | 0 (0.00 %) · 0 | 456 · 2.62 · 15 |
| w|6|37 | лонг | 0.97 / ∞ / 4.21 / 1.75 | 2.31 / 0.97 | 800 | 28 | 1 124 / 1 276 | 18.0 % | 6 | 0 (0.00 %) · 0 | -402 · 0.65 · 21 |
| w|6|37 | шорт | ∞ / ∞ / 18.19 / 4.41 | 11.30 / 4.41 | 562 | 12 | 196 / 344 | 35.4 % | 6 | 0 (0.00 %) · 0 | 805 · 25.05 · 17 |
| w|6|38 | лонг | 1.02 / ∞ / 4.28 / 2.68 | 2.66 / 1.02 | 881 | 28 | 753 / 881 | 24.7 % | 6 | 0 (0.00 %) · 0 | -783 · 0.44 · 18 |
| w|6|38 | шорт | 1.27 / ∞ / 158.19 / 4.00 | 54.49 / 1.27 | 527 | 13 | 283 / 342 | 26.5 % | 6 | 0 (0.00 %) · 0 | 562 · 7.55 · 15 |
| w|6|39 | лонг | 1.17 / ∞ / 4.01 / 2.74 | 2.64 / 1.17 | 895 | 26 | 839 / 1 000 | 23.5 % | 6 | 0 (0.00 %) · 0 | -674 · 0.47 · 16 |
| w|6|39 | шорт | 1.54 / ∞ / 142.91 / 3.40 | 49.28 / 1.54 | 478 | 12 | 289 / 441 | 21.9 % | 7 | 0 (0.00 %) · 0 | 735 · 9.57 · 17 |
| w|6|40 | лонг | 0.66 / ∞ / 8.21 / 3.22 | 4.03 / 0.66 | 959 | 30 | 1 058 / 1 214 | 22.7 % | 6 | 0 (0.00 %) · 0 | -815 · 0.43 · 18 |
| w|6|40 | шорт | 2.37 / ∞ / 190.41 / 3.16 | 65.31 / 2.37 | 615 | 14 | 289 / 441 | 34.5 % | 6 | 0 (0.00 %) · 0 | 612 · 3.17 · 21 |
| w|6|41 | лонг | 0.82 / ∞ / 7.23 / 4.82 | 4.29 / 0.82 | 892 | 28 | 1 113 / 1 119 | 22.1 % | 6 | 0 (0.00 %) · 0 | -466 · 0.61 · 20 |
| w|6|41 | шорт | 1.81 / ∞ / 27.08 / 2.47 | 10.45 / 1.81 | 536 | 14 | 283 / 356 | 29.6 % | 6 | 0 (0.00 %) · 0 | 597 · 7.97 · 17 |
| w|6|42 | лонг | 1.08 / ∞ / 4.13 / 7.00 | 4.07 / 1.08 | 1 039 | 28 | 819 / 947 | 28.1 % | 6 | 0 (0.00 %) · 0 | -656 · 0.48 · 17 |
| w|6|42 | шорт | 1.77 / ∞ / 13.56 / 3.07 | 6.13 / 1.77 | 445 | 13 | 289 / 441 | 26.4 % | 6 | 0 (0.00 %) · 0 | 547 · 7.38 · 18 |
| w|6|43 | лонг | 0.89 / ∞ / 2.78 / 1.65 | 1.77 / 0.89 | 655 | 26 | 1 106 / 1 234 | 15.4 % | 6 | 0 (0.00 %) · 0 | -635 · 0.50 · 18 |
| w|6|43 | шорт | 1.67 / ∞ / 17.77 / 2.61 | 7.35 / 1.67 | 420 | 12 | 283 / 344 | 21.1 % | 6 | 0 (0.00 %) · 0 | 863 · 11.06 · 20 |
| w|6|44 | лонг | 0.85 / ∞ / 4.28 / 1.35 | 2.16 / 0.85 | 658 | 28 | 1 113 / 1 132 | 16.2 % | 6 | 0 (0.00 %) · 0 | -717 · 0.41 · 16 |
| w|6|44 | шорт | ∞ / ∞ / 21.21 / 3.93 | 12.57 / 3.93 | 614 | 12 | 196 / 310 | 32.0 % | 6 | 0 (0.00 %) · 0 | 887 · 17.97 · 19 |
| w|6|45 | лонг | 1.39 / ∞ / 3.74 / 3.66 | 2.93 / 1.39 | 1 065 | 30 | 771 / 899 | 28.8 % | 6 | 0 (0.00 %) · 0 | -718 · 0.41 · 17 |
| w|6|45 | шорт | 79.39 / ∞ / 14.65 / 3.15 | 32.39 / 3.15 | 496 | 13 | 213 / 344 | 29.4 % | 6 | 0 (0.00 %) · 0 | 390 · 2.17 · 17 |
| w|6|46 | лонг | 1.09 / ∞ / 4.13 / 1.77 | 2.33 / 1.09 | 840 | 29 | 1 032 / 1 159 | 20.4 % | 6 | 0 (0.00 %) · 0 | -163 · 0.80 · 17 |
| w|6|46 | шорт | 2.37 / ∞ / 138.01 / 39.91 | 60.10 / 2.37 | 545 | 12 | 289 / 441 | 29.0 % | 6 | 0 (0.00 %) · 0 | 207 · 1.62 · 15 |
| w|6|47 | лонг | 1.35 / ∞ / 3.97 / 4.06 | 3.12 / 1.35 | 973 | 28 | 777 / 797 | 28.6 % | 6 | 0 (0.00 %) · 0 | -928 · 0.45 · 23 |
| w|6|47 | шорт | 2.01 / ∞ / 17.92 / 3.06 | 7.66 / 2.01 | 462 | 12 | 283 / 471 | 20.6 % | 6 | 0 (0.00 %) · 0 | 657 · 20.61 · 14 |
| w|6|48 | лонг | 0.89 / ∞ / 10.33 / 3.75 | 4.99 / 0.89 | 981 | 28 | 1 088 / 1 216 | 23.2 % | 6 | 0 (0.00 %) · 0 | -382 · 0.62 · 17 |
| w|6|48 | шорт | 1.27 / ∞ / 155.07 / 3.53 | 53.29 / 1.27 | 482 | 12 | 283 / 342 | 30.4 % | 6 | 0 (0.00 %) · 0 | 798 · 16.27 · 18 |
| w|6|49 | лонг | 1.67 / ∞ / 5.92 / 1.60 | 3.06 / 1.60 | 980 | 29 | 829 / 957 | 25.0 % | 6 | 0 (0.00 %) · 0 | -719 · 0.50 · 21 |
| w|6|49 | шорт | ∞ / ∞ / 148.55 / 3.66 | 76.11 / 3.66 | 584 | 13 | 196 / 272 | 31.7 % | 6 | 0 (0.00 %) · 0 | 980 · 12.43 · 22 |
| w|6|50 | лонг | 0.84 / ∞ / 4.51 / 2.90 | 2.75 / 0.84 | 807 | 28 | 1 032 / 1 159 | 19.6 % | 6 | 0 (0.00 %) · 0 | -306 · 0.70 · 18 |
| w|6|50 | шорт | 1.36 / ∞ / 22.22 / 2.27 | 8.62 / 1.36 | 471 | 12 | 283 / 393 | 29.7 % | 6 | 0 (0.00 %) · 0 | 660 · 8.70 · 17 |
| w|6|51 | лонг | 0.97 / ∞ / 3.70 / 1.55 | 2.07 / 0.97 | 666 | 28 | 1 022 / 1 150 | 16.2 % | 6 | 0 (0.00 %) · 0 | -831 · 0.41 · 18 |
| w|6|51 | шорт | ∞ / ∞ / 149.29 / 2.33 | 75.81 / 2.33 | 601 | 12 | 213 / 314 | 36.9 % | 6 | 0 (0.00 %) · 0 | 385 · 2.55 · 15 |
| w|6|52 | лонг | 1.11 / ∞ / 4.61 / 3.14 | 2.96 / 1.11 | 1 014 | 29 | 1 032 / 1 159 | 24.6 % | 6 | 0 (0.00 %) · 0 | -374 · 0.62 · 17 |
| w|6|52 | шорт | 2.28 / ∞ / 24.64 / 2.68 | 9.87 / 2.28 | 568 | 14 | 283 / 344 | 31.8 % | 6 | 0 (0.00 %) · 0 | 472 · 2.41 · 17 |
| w|6|53 | лонг | 1.04 / ∞ / 3.83 / 1.98 | 2.28 / 1.04 | 869 | 29 | 1 103 / 1 110 | 21.6 % | 6 | 0 (0.00 %) · 0 | -700 · 0.43 · 17 |
| w|6|53 | шорт | 2.10 / ∞ / 163.38 / 3.87 | 56.45 / 2.10 | 579 | 13 | 289 / 441 | 26.5 % | 6 | 0 (0.00 %) · 0 | 628 · 8.33 · 17 |
| w|6|54 | лонг | 1.05 / ∞ / 7.55 / 2.56 | 3.72 / 1.05 | 938 | 29 | 1 097 / 1 224 | 22.1 % | 6 | 0 (0.00 %) · 0 | -366 · 0.62 · 17 |
| w|6|54 | шорт | 106.30 / ∞ / 28.63 / 3.24 | 46.06 / 3.24 | 688 | 14 | 213 / 314 | 45.1 % | 6 | 0 (0.00 %) · 0 | 521 · 2.85 · 20 |
| w|6|55 | лонг | 1.16 / ∞ / 3.38 / 3.55 | 2.70 / 1.16 | 895 | 29 | 834 / 841 | 25.7 % | 6 | 0 (0.00 %) · 0 | -788 · 0.47 · 20 |
| w|6|55 | шорт | 1.88 / ∞ / 159.64 / 57.59 | 73.04 / 1.88 | 579 | 12 | 283 / 342 | 29.2 % | 6 | 0 (0.00 %) · 0 | 334 · 2.19 · 17 |
| w|6|56 | лонг | 0.97 / ∞ / 3.35 / 2.59 | 2.30 / 0.97 | 854 | 28 | 1 106 / 1 234 | 20.0 % | 6 | 0 (0.00 %) · 0 | -229 · 0.76 · 18 |
| w|6|56 | шорт | 2.01 / ∞ / 19.74 / 27.72 | 16.49 / 2.01 | 620 | 14 | 283 / 344 | 31.2 % | 6 | 0 (0.00 %) · 0 | 683 · 3.42 · 20 |
| w|6|57 | лонг | 1.16 / ∞ / 6.90 / 1.87 | 3.31 / 1.16 | 888 | 29 | 819 / 947 | 24.0 % | 6 | 0 (0.00 %) · 0 | -1 045 · 0.38 · 21 |
| w|6|57 | шорт | 1.81 / ∞ / 20.11 / 3.88 | 8.60 / 1.81 | 539 | 14 | 283 / 344 | 33.9 % | 6 | 0 (0.00 %) · 0 | 363 · 2.09 · 19 |
| w|6|58 | лонг | 0.79 / ∞ / 4.15 / 1.02 | 1.99 / 0.79 | 619 | 28 | 1 061 / 1 207 | 14.7 % | 6 | 0 (0.00 %) · 0 | -103 · 0.86 · 16 |
| w|6|58 | шорт | 1.91 / ∞ / 19.34 / 40.53 | 20.59 / 1.91 | 533 | 12 | 283 / 342 | 31.7 % | 6 | 0 (0.00 %) · 0 | 896 · 27.76 · 18 |
| w|6|59 | лонг | 0.82 / ∞ / 3.11 / 1.96 | 1.96 / 0.82 | 719 | 28 | 1 106 / 1 234 | 16.9 % | 6 | 0 (0.00 %) · 0 | -454 · 0.62 · 20 |
| w|6|59 | шорт | ∞ / ∞ / 138.10 / 2.97 | 70.54 / 2.97 | 554 | 12 | 196 / 291 | 37.4 % | 6 | 0 (0.00 %) · 0 | 534 · 3.15 · 17 |
| w|6|60 | лонг | 1.05 / ∞ / 2.92 / 1.46 | 1.81 / 1.05 | 667 | 30 | 1 106 / 1 234 | 15.6 % | 6 | 0 (0.00 %) · 0 | -593 · 0.51 · 18 |
| w|6|60 | шорт | 2.14 / ∞ / 20.36 / 3.10 | 8.53 / 2.14 | 551 | 13 | 283 / 344 | 27.7 % | 6 | 0 (0.00 %) · 0 | 563 · 2.87 · 19 |
| w|6|61 | лонг | 1.22 / ∞ / 3.26 / 1.26 | 1.92 / 1.22 | 765 | 30 | 781 / 933 | 20.9 % | 6 | 0 (0.00 %) · 0 | -649 · 0.49 · 18 |
| w|6|61 | шорт | ∞ / ∞ / 17.73 / 4.31 | 11.02 / 4.31 | 627 | 12 | 196 / 271 | 43.5 % | 6 | 0 (0.00 %) · 0 | 584 · 3.07 · 20 |
| w|6|62 | лонг | 1.18 / ∞ / 4.05 / 1.88 | 2.37 / 1.18 | 826 | 30 | 1 103 / 1 122 | 20.4 % | 6 | 0 (0.00 %) · 0 | -568 · 0.51 · 18 |
| w|6|62 | шорт | 62.73 / ∞ / 128.92 / 4.42 | 65.36 / 4.42 | 579 | 13 | 196 / 272 | 31.4 % | 6 | 0 (0.00 %) · 0 | 598 · 7.98 · 17 |
| w|6|63 | лонг | 1.66 / ∞ / 2.97 / 2.20 | 2.28 / 1.66 | 961 | 29 | 763 / 891 | 26.1 % | 6 | 0 (0.00 %) · 0 | -799 · 0.44 · 20 |
| w|6|63 | шорт | 1.67 / ∞ / 163.90 / 3.87 | 56.48 / 1.67 | 570 | 13 | 283 / 342 | 28.7 % | 6 | 0 (0.00 %) · 0 | 614 · ∞ · 15 |
| w|6|64 | лонг | 1.22 / ∞ / 3.13 / 1.71 | 2.02 / 1.22 | 803 | 29 | 768 / 788 | 23.8 % | 6 | 0 (0.00 %) · 0 | -608 · 0.52 · 19 |
| w|6|64 | шорт | 2.73 / ∞ / 14.80 / 3.59 | 7.04 / 2.73 | 514 | 12 | 283 / 344 | 30.5 % | 6 | 0 (0.00 %) · 0 | 493 · 2.47 · 21 |
| w|6|65 | лонг | 0.90 / ∞ / 3.54 / 1.61 | 2.02 / 0.90 | 651 | 28 | 1 088 / 1 216 | 15.4 % | 6 | 0 (0.00 %) · 0 | -744 · 0.49 · 20 |
| w|6|65 | шорт | ∞ / ∞ / ∞ / 3.55 | 3.55 / 3.55 | 601 | 12 | 196 / 272 | 32.6 % | 6 | 0 (0.00 %) · 0 | 508 · 2.80 · 18 |
| w|6|66 | лонг | 0.85 / ∞ / 2.91 / 1.82 | 1.86 / 0.85 | 685 | 27 | 1 040 / 1 183 | 16.5 % | 6 | 0 (0.00 %) · 0 | -867 · 0.40 · 18 |
| w|6|66 | шорт | 1.90 / ∞ / 157.19 / 50.52 | 69.87 / 1.90 | 572 | 12 | 283 / 342 | 28.8 % | 6 | 0 (0.00 %) · 0 | 383 · 2.54 · 15 |
| w|6|67 | лонг | 1.28 / ∞ / 3.19 / 1.99 | 2.15 / 1.28 | 841 | 30 | 819 / 962 | 22.6 % | 6 | 0 (0.00 %) · 0 | -936 · 0.36 · 18 |
| w|6|67 | шорт | 1.67 / ∞ / 18.42 / 3.19 | 7.76 / 1.67 | 499 | 13 | 283 / 407 | 23.6 % | 6 | 0 (0.00 %) · 0 | 431 · 2.29 · 19 |
| w|6|68 | лонг | 0.95 / ∞ / 3.24 / 1.13 | 1.77 / 0.95 | 595 | 29 | 1 031 / 1 158 | 14.5 % | 6 | 0 (0.00 %) · 0 | -411 · 0.60 · 17 |
| w|6|68 | шорт | 2.01 / ∞ / 20.35 / 18.46 | 13.61 / 2.01 | 544 | 12 | 283 / 342 | 34.4 % | 6 | 0 (0.00 %) · 0 | 292 · 1.87 · 18 |
| w|6|69 | лонг | 1.07 / ∞ / 4.38 / 1.65 | 2.37 / 1.07 | 865 | 29 | 863 / 914 | 23.9 % | 6 | 0 (0.00 %) · 0 | -367 · 0.63 · 18 |
| w|6|69 | шорт | ∞ / ∞ / 170.24 / 4.03 | 87.13 / 4.03 | 680 | 14 | 196 / 271 | 47.2 % | 6 | 0 (0.00 %) · 0 | 510 · 3.05 · 17 |
| w|6|70 | лонг | 1.02 / ∞ / 4.14 / 2.48 | 2.55 / 1.02 | 836 | 28 | 1 106 / 1 234 | 19.6 % | 6 | 0 (0.00 %) · 0 | -541 · 0.55 · 17 |
| w|6|70 | шорт | 106.30 / ∞ / 163.48 / 3.59 | 91.12 / 3.59 | 653 | 13 | 213 / 314 | 40.1 % | 6 | 0 (0.00 %) · 0 | 331 · 1.99 · 18 |
| w|6|71 | лонг | 1.20 / ∞ / 4.43 / 1.87 | 2.50 / 1.20 | 895 | 28 | 837 / 965 | 24.0 % | 6 | 0 (0.00 %) · 0 | -641 · 0.46 · 18 |
| w|6|71 | шорт | 2.01 / ∞ / 139.94 / 62.09 | 68.01 / 2.01 | 601 | 12 | 283 / 342 | 30.3 % | 6 | 0 (0.00 %) · 0 | 745 · 9.69 · 19 |
| w|6|72 | лонг | 1.32 / ∞ / 4.50 / 3.14 | 2.99 / 1.32 | 943 | 29 | 771 / 899 | 26.2 % | 6 | 0 (0.00 %) · 0 | -547 · 0.53 · 18 |
| w|6|72 | шорт | ∞ / ∞ / 104.27 / 21.89 | 63.08 / 21.89 | 539 | 11 | 17 / 238 | 30.3 % | 6 | 0 (0.00 %) · 0 | 259 · 2.04 · 14 |
| w|6|73 | лонг | 1.50 / ∞ / 3.96 / 1.94 | 2.47 / 1.50 | 833 | 28 | 763 / 891 | 23.3 % | 6 | 0 (0.00 %) · 0 | -715 · 0.50 · 20 |
| w|6|73 | шорт | 2.42 / ∞ / ∞ / 3.22 | 2.82 / 2.42 | 536 | 12 | 283 / 342 | 27.0 % | 6 | 0 (0.00 %) · 0 | 498 · 2.77 · 19 |
| w|6|74 | лонг | 0.89 / ∞ / 3.88 / 1.88 | 2.22 / 0.89 | 721 | 28 | 1 088 / 1 216 | 17.5 % | 6 | 0 (0.00 %) · 0 | -1 002 · 0.40 · 19 |
| w|6|74 | шорт | 1.60 / ∞ / 140.37 / 4.15 | 48.71 / 1.60 | 530 | 13 | 283 / 342 | 26.7 % | 6 | 0 (0.00 %) · 0 | 608 · 3.16 · 19 |
| w|6|75 | лонг | 0.89 / ∞ / 4.19 / 4.37 | 3.15 / 0.89 | 801 | 28 | 1 040 / 1 168 | 19.4 % | 6 | 0 (0.00 %) · 0 | -569 · 0.54 · 19 |
| w|6|75 | шорт | 2.11 / ∞ / ∞ / 4.15 | 3.13 / 2.11 | 625 | 13 | 283 / 342 | 31.5 % | 6 | 0 (0.00 %) · 0 | 504 · 2.79 · 17 |
| w|6|76 | лонг | 0.97 / ∞ / 3.10 / 1.62 | 1.90 / 0.97 | 708 | 29 | 1 131 / 1 162 | 16.8 % | 6 | 0 (0.00 %) · 0 | -460 · 0.60 · 17 |
| w|6|76 | шорт | 2.01 / ∞ / 178.87 / 2.98 | 61.28 / 2.01 | 530 | 12 | 283 / 342 | 33.5 % | 7 | 0 (0.00 %) · 0 | 638 · 13.20 · 18 |
| w|6|77 | лонг | 1.01 / ∞ / 3.55 / 7.66 | 4.07 / 1.01 | 1 038 | 30 | 1 040 / 1 168 | 25.1 % | 6 | 0 (0.00 %) · 0 | -793 · 0.46 · 19 |
| w|6|77 | шорт | 1.24 / ∞ / ∞ / 3.20 | 2.22 / 1.24 | 456 | 12 | 289 / 441 | 20.9 % | 6 | 0 (0.00 %) · 0 | 755 · 9.80 · 18 |
| w|6|78 | лонг | 1.06 / ∞ / 2.95 / 1.76 | 1.92 / 1.06 | 748 | 27 | 1 121 / 1 140 | 18.3 % | 6 | 0 (0.00 %) · 0 | -843 · 0.42 · 20 |
| w|6|78 | шорт | 1.57 / ∞ / 17.49 / 2.44 | 7.17 / 1.57 | 406 | 13 | 289 / 441 | 22.8 % | 6 | 0 (0.00 %) · 0 | 639 · 3.27 · 20 |
| w|6|79 | лонг | 1.04 / ∞ / 3.60 / 1.27 | 1.97 / 1.04 | 748 | 29 | 1 098 / 1 226 | 17.6 % | 6 | 0 (0.00 %) · 0 | -144 · 0.81 · 16 |
| w|6|79 | шорт | 2.32 / ∞ / 20.28 / 3.37 | 8.66 / 2.32 | 539 | 12 | 283 / 344 | 27.1 % | 6 | 0 (0.00 %) · 0 | 779 · 10.08 · 18 |
| w|6|80 | лонг | 1.26 / ∞ / 10.18 / 3.03 | 4.82 / 1.26 | 1 012 | 27 | 837 / 965 | 27.1 % | 6 | 0 (0.00 %) · 0 | -642 · 0.50 · 19 |
| w|6|80 | шорт | 3.06 / ∞ / 152.49 / 2.77 | 52.77 / 2.77 | 589 | 13 | 283 / 445 | 26.9 % | 6 | 0 (0.00 %) · 0 | 215 · 1.64 · 15 |
| w|6|81 | лонг | 1.41 / ∞ / 4.85 / 2.65 | 2.97 / 1.41 | 1 004 | 28 | 786 / 805 | 29.4 % | 6 | 0 (0.00 %) · 0 | -702 · 0.51 · 21 |
| w|6|81 | шорт | 1.00 / ∞ / 20.49 / 3.06 | 8.18 / 1.00 | 439 | 13 | 289 / 441 | 24.6 % | 6 | 0 (0.00 %) · 0 | 557 · 2.98 · 19 |
| w|6|82 | лонг | 1.23 / ∞ / 5.30 / 2.59 | 3.04 / 1.23 | 957 | 28 | 781 / 933 | 26.1 % | 6 | 0 (0.00 %) · 0 | -1 061 · 0.37 · 20 |
| w|6|82 | шорт | ∞ / ∞ / 22.96 / 57.37 | 40.16 / 22.96 | 722 | 13 | 41 / 344 | 36.3 % | 6 | 0 (0.00 %) · 0 | 696 · 14.32 · 20 |
| w|6|83 | лонг | 1.00 / ∞ / 4.23 / 1.53 | 2.25 / 1.00 | 726 | 30 | 1 049 / 1 200 | 17.3 % | 6 | 0 (0.00 %) · 0 | -766 · 0.40 · 17 |
| w|6|83 | шорт | 1.24 / ∞ / 17.75 / 3.56 | 7.52 / 1.24 | 450 | 13 | 289 / 441 | 20.6 % | 7 | 0 (0.00 %) · 0 | 922 · 11.75 · 22 |
| w|6|84 | лонг | 0.96 / ∞ / 8.23 / 2.44 | 3.87 / 0.96 | 860 | 28 | 1 058 / 1 210 | 20.4 % | 6 | 0 (0.00 %) · 0 | -852 · 0.41 · 19 |
| w|6|84 | шорт | 2.97 / ∞ / 122.11 / 60.95 | 62.01 / 2.97 | 637 | 13 | 283 / 342 | 40.2 % | 6 | 0 (0.00 %) · 0 | 354 · 2.26 · 18 |
| w|6|85 | лонг | 1.10 / ∞ / 4.27 / 1.12 | 2.16 / 1.10 | 713 | 29 | 847 / 999 | 18.8 % | 6 | 0 (0.00 %) · 0 | -508 · 0.55 · 18 |
| w|6|85 | шорт | 1.02 / ∞ / 27.00 / 2.91 | 10.31 / 1.02 | 507 | 13 | 283 / 342 | 30.1 % | 6 | 0 (0.00 %) · 0 | 717 · 3.54 · 22 |
| w|6|86 | лонг | 1.37 / ∞ / 6.98 / 3.13 | 3.83 / 1.37 | 1 081 | 30 | 829 / 957 | 29.1 % | 6 | 0 (0.00 %) · 0 | -928 · 0.38 · 18 |
| w|6|86 | шорт | 1.24 / ∞ / 19.29 / 2.61 | 7.71 / 1.24 | 445 | 13 | 289 / 441 | 23.6 % | 6 | 0 (0.00 %) · 0 | 687 · 9.01 · 18 |
| w|6|87 | лонг | 1.33 / ∞ / 4.27 / 7.77 | 4.46 / 1.33 | 1 067 | 29 | 837 / 965 | 28.6 % | 6 | 0 (0.00 %) · 0 | -872 · 0.40 · 19 |
| w|6|87 | шорт | 1.43 / ∞ / 20.45 / 3.63 | 8.50 / 1.43 | 498 | 13 | 283 / 342 | 29.6 % | 6 | 0 (0.00 %) · 0 | 429 · 2.52 · 16 |
| w|6|88 | лонг | 0.96 / ∞ / 4.43 / 2.21 | 2.53 / 0.96 | 903 | 30 | 1 098 / 1 226 | 21.2 % | 6 | 0 (0.00 %) · 0 | -352 · 0.66 · 18 |
| w|6|88 | шорт | 2.10 / ∞ / 144.63 / 3.77 | 50.17 / 2.10 | 548 | 13 | 289 / 441 | 25.1 % | 6 | 0 (0.00 %) · 0 | 726 · 9.46 · 19 |
| w|6|89 | лонг | 1.14 / ∞ / 3.34 / 1.40 | 1.96 / 1.14 | 857 | 32 | 1 032 / 1 159 | 20.3 % | 6 | 0 (0.00 %) · 0 | -513 · 0.58 · 19 |
| w|6|89 | шорт | 2.31 / ∞ / 21.96 / 2.31 | 8.86 / 2.31 | 501 | 12 | 283 / 344 | 31.5 % | 6 | 0 (0.00 %) · 0 | 567 · ∞ · 12 |
| w|6|90 | лонг | 1.26 / ∞ / 4.62 / 1.68 | 2.52 / 1.26 | 915 | 30 | 1 022 / 1 150 | 22.3 % | 6 | 0 (0.00 %) · 0 | -1 004 · 0.33 · 17 |
| w|6|90 | шорт | 1.91 / ∞ / 19.72 / 3.27 | 8.30 / 1.91 | 526 | 13 | 283 / 344 | 31.2 % | 6 | 0 (0.00 %) · 0 | 587 · 3.36 · 17 |
| w|6|91 | лонг | 0.95 / ∞ / 3.45 / 1.74 | 2.05 / 0.95 | 777 | 29 | 1 113 / 1 132 | 19.1 % | 6 | 0 (0.00 %) · 0 | -501 · 0.57 · 17 |
| w|6|91 | шорт | 2.97 / ∞ / 174.46 / 26.21 | 67.88 / 2.97 | 716 | 14 | 283 / 342 | 36.1 % | 6 | 0 (0.00 %) · 0 | 654 · 13.52 · 17 |
| w|6|92 | лонг | 0.83 / ∞ / 3.24 / 5.53 | 3.20 / 0.83 | 869 | 28 | 1 098 / 1 226 | 20.4 % | 6 | 0 (0.00 %) · 0 | -917 · 0.39 · 20 |
| w|6|92 | шорт | 2.01 / ∞ / 20.71 / 3.82 | 8.85 / 2.01 | 576 | 14 | 283 / 344 | 29.0 % | 6 | 0 (0.00 %) · 0 | 521 · 3.10 · 17 |
| w|6|93 | лонг | 1.31 / ∞ / 2.83 / 2.58 | 2.24 / 1.31 | 846 | 27 | 771 / 899 | 22.9 % | 6 | 0 (0.00 %) · 0 | -661 · 0.43 · 17 |
| w|6|93 | шорт | ∞ / ∞ / 134.22 / 4.28 | 69.25 / 4.28 | 666 | 13 | 196 / 272 | 36.1 % | 6 | 0 (0.00 %) · 0 | 529 · 2.88 · 18 |
| w|6|94 | лонг | 0.93 / ∞ / 4.69 / 2.55 | 2.72 / 0.93 | 868 | 28 | 1 032 / 1 237 | 20.3 % | 6 | 0 (0.00 %) · 0 | -193 · 0.79 · 19 |
| w|6|94 | шорт | 1.60 / ∞ / ∞ / 3.10 | 2.35 / 1.60 | 534 | 12 | 283 / 342 | 26.9 % | 6 | 0 (0.00 %) · 0 | 408 · 2.64 · 15 |
| w|6|95 | лонг | 1.09 / ∞ / 5.24 / 2.45 | 2.93 / 1.09 | 965 | 30 | 1 055 / 1 074 | 24.4 % | 6 | 0 (0.00 %) · 0 | -784 · 0.46 · 19 |
| w|6|95 | шорт | 2.07 / ∞ / 25.05 / 3.11 | 10.08 / 2.07 | 577 | 14 | 289 / 441 | 26.5 % | 6 | 0 (0.00 %) · 0 | 779 · 15.90 · 19 |
| w|6|96 | лонг | 0.77 / ∞ / 4.14 / 3.07 | 2.66 / 0.77 | 878 | 29 | 1 127 / 1 288 | 20.1 % | 6 | 0 (0.00 %) · 0 | -782 · 0.44 · 18 |
| w|6|96 | шорт | 1.91 / ∞ / 16.87 / 61.35 | 26.71 / 1.91 | 571 | 13 | 283 / 344 | 28.7 % | 6 | 0 (0.00 %) · 0 | 343 · 2.22 · 17 |
| w|6|97 | лонг | 0.90 / ∞ / 4.89 / 2.44 | 2.75 / 0.90 | 976 | 30 | 1 098 / 1 226 | 23.0 % | 6 | 0 (0.00 %) · 0 | -439 · 0.57 · 16 |
| w|6|97 | шорт | 2.45 / ∞ / 15.16 / 3.42 | 7.01 / 2.45 | 485 | 13 | 283 / 344 | 28.7 % | 6 | 0 (0.00 %) · 0 | 466 · 2.39 · 20 |
| w|6|98 | лонг | 1.00 / ∞ / 3.92 / 1.16 | 2.03 / 1.00 | 667 | 30 | 1 022 / 1 150 | 16.3 % | 6 | 0 (0.00 %) · 0 | -811 · 0.42 · 18 |
| w|6|98 | шорт | 1.43 / ∞ / 17.04 / 2.95 | 7.14 / 1.43 | 433 | 12 | 283 / 433 | 20.0 % | 6 | 0 (0.00 %) · 0 | 308 · 2.24 · 13 |
| w|6|99 | лонг | 0.68 / ∞ / 3.97 / 2.94 | 2.53 / 0.68 | 707 | 27 | 1 061 / 1 207 | 16.8 % | 6 | 0 (0.00 %) · 0 | -787 · 0.44 · 20 |
| w|6|99 | шорт | 1.91 / ∞ / 24.08 / 3.90 | 9.96 / 1.91 | 553 | 12 | 283 / 342 | 34.9 % | 6 | 0 (0.00 %) · 0 | 565 · 7.59 · 16 |
| w|6|100 | лонг | 1.31 / ∞ / 2.81 / 1.57 | 1.89 / 1.31 | 682 | 28 | 763 / 891 | 19.1 % | 6 | 0 (0.00 %) · 0 | -537 · 0.58 · 20 |
| w|6|100 | шорт | 2.52 / ∞ / 16.95 / 3.48 | 7.65 / 2.52 | 514 | 14 | 283 / 344 | 25.8 % | 6 | 0 (0.00 %) · 0 | 439 · 2.32 · 20 |
| w|6|101 | лонг | 0.99 / ∞ / 4.53 / 2.32 | 2.61 / 0.99 | 857 | 27 | 847 / 999 | 22.6 % | 6 | 0 (0.00 %) · 0 | -804 · 0.46 · 20 |
| w|6|101 | шорт | ∞ / ∞ / 23.00 / 49.18 | 36.09 / 23.00 | 731 | 14 | 13 / 238 | 41.2 % | 6 | 0 (0.00 %) · 0 | 539 · 2.91 · 18 |
| w|6|102 | лонг | 1.32 / ∞ / 4.10 / 2.30 | 2.57 / 1.32 | 897 | 29 | 819 / 947 | 24.3 % | 6 | 0 (0.00 %) · 0 | -820 · 0.45 · 18 |
| w|6|102 | шорт | ∞ / ∞ / 144.69 / 68.79 | 106.74 / 68.79 | 661 | 13 | 13 / 238 | 37.2 % | 6 | 0 (0.00 %) · 0 | 366 · 2.30 · 16 |
| w|6|103 | лонг | 0.79 / ∞ / 5.59 / 1.42 | 2.60 / 0.79 | 799 | 28 | 1 142 / 1 182 | 19.2 % | 6 | 0 (0.00 %) · 0 | -612 · 0.49 · 17 |
| w|6|103 | шорт | 1.02 / ∞ / ∞ / 59.54 | 30.28 / 1.02 | 611 | 12 | 283 / 342 | 30.8 % | 6 | 0 (0.00 %) · 0 | 667 · 3.37 · 19 |
| w|6|104 | лонг | 1.10 / ∞ / 4.66 / 4.30 | 3.35 / 1.10 | 849 | 27 | 1 040 / 1 168 | 20.5 % | 6 | 0 (0.00 %) · 0 | -386 · 0.62 · 18 |
| w|6|104 | шорт | 1.24 / ∞ / 17.20 / 3.19 | 7.21 / 1.24 | 448 | 14 | 289 / 445 | 20.5 % | 6 | 0 (0.00 %) · 0 | 662 · ∞ · 16 |
| w|6|105 | лонг | 1.05 / ∞ / 4.13 / 1.95 | 2.38 / 1.05 | 849 | 30 | 1 046 / 1 066 | 21.6 % | 6 | 0 (0.00 %) · 0 | -660 · 0.43 · 16 |
| w|6|105 | шорт | 2.14 / ∞ / 21.42 / 57.97 | 27.18 / 2.14 | 626 | 13 | 283 / 344 | 31.5 % | 6 | 0 (0.00 %) · 0 | 381 · 2.35 · 17 |
| w|6|106 | лонг | 0.91 / ∞ / 6.47 / 7.35 | 4.91 / 0.91 | 1 055 | 28 | 1 121 / 1 140 | 25.9 % | 6 | 0 (0.00 %) · 0 | -863 · 0.42 · 20 |
| w|6|106 | шорт | ∞ / ∞ / 18.07 / 3.90 | 10.99 / 3.90 | 570 | 12 | 213 / 344 | 28.6 % | 6 | 0 (0.00 %) · 0 | 794 · 10.26 · 17 |
| w|6|107 | лонг | 0.91 / ∞ / 4.18 / 1.48 | 2.19 / 0.91 | 688 | 29 | 1 040 / 1 192 | 16.4 % | 6 | 0 (0.00 %) · 0 | -116 · 0.85 · 17 |
| w|6|107 | шорт | 1.67 / ∞ / ∞ / 3.09 | 2.38 / 1.67 | 497 | 12 | 283 / 347 | 29.3 % | 6 | 0 (0.00 %) · 0 | 456 · 2.36 · 20 |
| w|6|108 | лонг | 1.00 / ∞ / 3.78 / 3.37 | 2.71 / 1.00 | 960 | 30 | 1 040 / 1 168 | 23.2 % | 6 | 0 (0.00 %) · 0 | -1 063 · 0.37 · 20 |
| w|6|108 | шорт | ∞ / ∞ / 20.29 / 3.03 | 11.66 / 3.03 | 599 | 12 | 230 / 314 | 31.1 % | 6 | 0 (0.00 %) · 0 | 648 · 20.37 · 17 |
| w|6|109 | лонг | 1.05 / ∞ / 6.16 / 2.27 | 3.16 / 1.05 | 854 | 28 | 1 050 / 1 215 | 20.2 % | 6 | 0 (0.00 %) · 0 | -824 · 0.43 · 20 |
| w|6|109 | шорт | 3.06 / ∞ / 21.65 / 26.19 | 16.97 / 3.06 | 680 | 14 | 283 / 344 | 40.3 % | 6 | 0 (0.00 %) · 0 | 605 · 3.15 · 22 |
| w|6|110 | лонг | 0.96 / ∞ / 3.16 / 1.97 | 2.03 / 0.96 | 756 | 30 | 1 111 / 1 118 | 18.7 % | 6 | 0 (0.00 %) · 0 | -462 · 0.62 · 19 |
| w|6|110 | шорт | 1.67 / ∞ / 20.02 / 3.31 | 8.33 / 1.67 | 498 | 14 | 283 / 426 | 28.5 % | 6 | 0 (0.00 %) · 0 | 398 · 2.41 · 17 |
| w|6|111 | лонг | 1.01 / ∞ / 4.29 / 2.35 | 2.55 / 1.01 | 846 | 29 | 1 032 / 1 159 | 20.5 % | 6 | 0 (0.00 %) · 0 | -755 · 0.47 · 21 |
| w|6|111 | шорт | 2.45 / ∞ / 25.54 / 3.52 | 10.50 / 2.45 | 575 | 13 | 283 / 407 | 27.2 % | 6 | 0 (0.00 %) · 0 | 591 · 3.10 · 19 |
| w|6|112 | лонг | 1.03 / ∞ / 5.80 / 4.63 | 3.82 / 1.03 | 1 032 | 30 | 1 097 / 1 224 | 24.3 % | 6 | 0 (0.00 %) · 0 | -970 · 0.42 · 22 |
| w|6|112 | шорт | ∞ / ∞ / 128.81 / 24.63 | 76.72 / 24.63 | 629 | 12 | 17 / 238 | 35.4 % | 6 | 0 (0.00 %) · 0 | 333 · 2.18 · 16 |
| w|6|113 | лонг | 1.13 / ∞ / 4.24 / 2.40 | 2.59 / 1.13 | 822 | 28 | 819 / 947 | 22.2 % | 6 | 0 (0.00 %) · 0 | -580 · 0.50 · 17 |
| w|6|113 | шорт | 1.67 / ∞ / 149.71 / 3.25 | 51.54 / 1.67 | 478 | 12 | 283 / 342 | 30.2 % | 7 | 0 (0.00 %) · 0 | 523 · 3.11 · 17 |
| w|6|114 | лонг | 0.86 / ∞ / 8.49 / 1.93 | 3.76 / 0.86 | 930 | 29 | 1 103 / 1 122 | 23.0 % | 6 | 0 (0.00 %) · 0 | -431 · 0.62 · 19 |
| w|6|114 | шорт | 1.94 / ∞ / 20.54 / 3.64 | 8.71 / 1.94 | 537 | 13 | 283 / 344 | 27.0 % | 6 | 0 (0.00 %) · 0 | 513 · 2.82 · 18 |
| w|6|115 | лонг | 0.95 / ∞ / 4.10 / 2.29 | 2.45 / 0.95 | 758 | 28 | 1 032 / 1 159 | 18.4 % | 6 | 0 (0.00 %) · 0 | -947 · 0.36 · 18 |
| w|6|115 | шорт | ∞ / ∞ / 19.69 / 2.92 | 11.31 / 2.92 | 596 | 14 | 213 / 452 | 33.1 % | 6 | 0 (0.00 %) · 0 | 567 · 7.61 · 15 |
| w|6|116 | лонг | 1.12 / ∞ / 3.78 / 2.79 | 2.57 / 1.12 | 837 | 27 | 777 / 797 | 24.7 % | 6 | 0 (0.00 %) · 0 | -334 · 0.65 · 18 |
| w|6|116 | шорт | 2.37 / ∞ / 187.24 / 3.98 | 64.53 / 2.37 | 625 | 13 | 289 / 441 | 28.6 % | 6 | 0 (0.00 %) · 0 | 770 · 9.98 · 19 |
| w|6|117 | лонг | 1.62 / ∞ / 3.28 / 1.91 | 2.27 / 1.62 | 872 | 28 | 837 / 965 | 21.6 % | 6 | 0 (0.00 %) · 0 | -796 · 0.47 · 20 |
| w|6|117 | шорт | 2.18 / ∞ / 22.39 / 4.08 | 9.55 / 2.18 | 609 | 14 | 283 / 344 | 30.6 % | 6 | 0 (0.00 %) · 0 | 454 · 2.36 · 20 |
| w|6|118 | лонг | 1.16 / ∞ / 4.23 / 1.33 | 2.24 / 1.16 | 750 | 28 | 829 / 957 | 20.2 % | 6 | 0 (0.00 %) · 0 | -747 · 0.48 · 20 |
| w|6|118 | шорт | 2.21 / ∞ / 144.99 / 61.36 | 69.52 / 2.21 | 600 | 12 | 283 / 342 | 30.3 % | 6 | 0 (0.00 %) · 0 | 591 · 3.38 · 19 |
| w|6|119 | лонг | 1.01 / ∞ / 6.38 / 2.70 | 3.36 / 1.01 | 918 | 28 | 1 037 / 1 044 | 23.6 % | 6 | 0 (0.00 %) · 0 | -827 · 0.43 · 18 |
| w|6|119 | шорт | 1.74 / ∞ / 164.82 / 2.89 | 56.48 / 1.74 | 500 | 14 | 289 / 441 | 26.6 % | 6 | 0 (0.00 %) · 0 | 561 · 2.99 · 18 |
| w|6|120 | лонг | 0.82 / ∞ / 4.61 / 1.52 | 2.32 / 0.82 | 736 | 27 | 1 032 / 1 159 | 17.4 % | 6 | 0 (0.00 %) · 0 | -792 · 0.47 · 19 |
| w|6|120 | шорт | 2.01 / ∞ / 145.39 / 2.43 | 49.94 / 2.01 | 497 | 12 | 283 / 452 | 27.6 % | 6 | 0 (0.00 %) · 0 | 877 · 11.23 · 20 |
| w|6|121 | лонг | 1.38 / ∞ / 2.61 / 1.59 | 1.86 / 1.38 | 735 | 28 | 829 / 957 | 19.8 % | 6 | 0 (0.00 %) · 0 | -787 · 0.44 · 20 |
| w|6|121 | шорт | 2.10 / ∞ / 26.40 / 2.71 | 10.40 / 2.10 | 532 | 13 | 289 / 441 | 28.3 % | 6 | 0 (0.00 %) · 0 | 619 · 8.22 · 16 |
| w|6|122 | лонг | 0.88 / ∞ / 2.97 / 2.96 | 2.27 / 0.88 | 776 | 27 | 1 106 / 1 234 | 18.2 % | 6 | 0 (0.00 %) · 0 | -883 · 0.37 · 19 |
| w|6|122 | шорт | ∞ / ∞ / 131.53 / 3.24 | 67.39 / 3.24 | 559 | 12 | 213 / 414 | 32.3 % | 6 | 0 (0.00 %) · 0 | 447 · 2.59 · 16 |
| w|6|123 | лонг | 0.93 / ∞ / 6.61 / 5.25 | 4.26 / 0.93 | 1 046 | 28 | 1 097 / 1 224 | 24.6 % | 6 | 0 (0.00 %) · 0 | -229 · 0.76 · 18 |
| w|6|123 | шорт | 1.91 / ∞ / 19.23 / 4.57 | 8.57 / 1.91 | 567 | 13 | 283 / 342 | 28.6 % | 6 | 0 (0.00 %) · 0 | 887 · 27.50 · 18 |
| w|6|124 | лонг | 0.91 / ∞ / 2.88 / 2.55 | 2.11 / 0.91 | 715 | 28 | 1 098 / 1 226 | 16.8 % | 6 | 0 (0.00 %) · 0 | -787 · 0.44 · 19 |
| w|6|124 | шорт | 1.67 / ∞ / 171.07 / 19.81 | 64.18 / 1.67 | 548 | 13 | 283 / 342 | 27.6 % | 6 | 0 (0.00 %) · 0 | 315 · 1.94 · 18 |
| w|6|125 | лонг | 0.88 / ∞ / 3.15 / 1.99 | 2.01 / 0.88 | 786 | 29 | 795 / 827 | 22.8 % | 6 | 0 (0.00 %) · 0 | -507 · 0.51 · 17 |
| w|6|125 | шорт | 2.52 / ∞ / 23.33 / 2.86 | 9.57 / 2.52 | 537 | 12 | 283 / 452 | 28.2 % | 6 | 0 (0.00 %) · 0 | 591 · 3.10 · 21 |
| w|6|126 | лонг | 1.08 / ∞ / 4.04 / 2.20 | 2.44 / 1.08 | 913 | 30 | 1 106 / 1 234 | 20.0 % | 6 | 0 (0.00 %) · 0 | -966 · 0.42 · 21 |
| w|6|126 | шорт | 1.67 / ∞ / 190.65 / 57.22 | 83.18 / 1.67 | 610 | 12 | 283 / 342 | 30.7 % | 6 | 0 (0.00 %) · 0 | 566 · 3.01 · 19 |
| w|6|127 | лонг | 1.36 / ∞ / 4.39 / 5.15 | 3.63 / 1.36 | 980 | 28 | 834 / 847 | 28.1 % | 6 | 0 (0.00 %) · 0 | -719 · 0.50 · 20 |
| w|6|127 | шорт | ∞ / ∞ / 21.02 / 3.48 | 12.25 / 3.48 | 599 | 13 | 196 / 271 | 41.6 % | 6 | 0 (0.00 %) · 0 | 769 · 15.72 · 17 |
| w|6|128 | лонг | 0.97 / ∞ / 3.31 / 1.81 | 2.03 / 0.97 | 745 | 27 | 768 / 788 | 22.1 % | 6 | 0 (0.00 %) · 0 | -56 · 0.92 · 16 |
| w|6|128 | шорт | 2.82 / ∞ / 22.86 / 3.48 | 9.72 / 2.82 | 654 | 14 | 283 / 407 | 30.9 % | 6 | 0 (0.00 %) · 0 | 411 · 2.23 · 17 |
| w|6|129 | лонг | 1.34 / ∞ / 4.39 / 2.86 | 2.87 / 1.34 | 981 | 29 | 829 / 957 | 26.4 % | 6 | 0 (0.00 %) · 0 | -641 · 0.50 · 19 |
| w|6|129 | шорт | 1.36 / ∞ / 22.38 / 2.88 | 8.87 / 1.36 | 472 | 12 | 283 / 433 | 21.8 % | 6 | 0 (0.00 %) · 0 | 639 · 8.46 · 18 |
| w|6|130 | лонг | 1.30 / ∞ / 5.94 / 2.38 | 3.21 / 1.30 | 1 071 | 30 | 855 / 1 007 | 29.6 % | 6 | 0 (0.00 %) · 0 | -1 065 · 0.37 · 21 |
| w|6|130 | шорт | 1.91 / ∞ / 17.27 / 2.58 | 7.26 / 1.91 | 410 | 12 | 283 / 384 | 22.0 % | 6 | 0 (0.00 %) · 0 | 542 · 3.18 · 16 |
| w|6|131 | лонг | 1.27 / ∞ / 3.80 / 1.35 | 2.14 / 1.27 | 780 | 28 | 777 / 785 | 23.2 % | 6 | 0 (0.00 %) · 0 | -468 · 0.59 · 18 |
| w|6|131 | шорт | 2.07 / ∞ / 20.58 / 3.23 | 8.63 / 2.07 | 552 | 14 | 289 / 441 | 27.8 % | 6 | 0 (0.00 %) · 0 | 885 · 11.33 · 22 |
| w|6|132 | лонг | 1.38 / ∞ / 4.11 / 3.04 | 2.85 / 1.38 | 988 | 29 | 771 / 899 | 27.5 % | 6 | 0 (0.00 %) · 0 | -826 · 0.42 · 19 |
| w|6|132 | шорт | 1.67 / ∞ / 20.90 / 3.84 | 8.80 / 1.67 | 551 | 13 | 283 / 342 | 27.8 % | 6 | 0 (0.00 %) · 0 | 450 · 2.81 · 17 |
| w|6|133 | лонг | 0.75 / ∞ / 3.95 / 5.05 | 3.25 / 0.75 | 911 | 28 | 1 051 / 1 210 | 21.6 % | 6 | 0 (0.00 %) · 0 | -994 · 0.41 · 20 |
| w|6|133 | шорт | 1.91 / ∞ / 140.01 / 2.21 | 48.05 / 1.91 | 445 | 13 | 283 / 356 | 29.5 % | 6 | 0 (0.00 %) · 0 | 710 · 9.28 · 20 |
| w|6|134 | лонг | 1.44 / ∞ / 3.24 / 2.37 | 2.35 / 1.44 | 947 | 29 | 763 / 891 | 26.4 % | 6 | 0 (0.00 %) · 0 | -529 · 0.56 · 19 |
| w|6|134 | шорт | 2.01 / ∞ / 21.35 / 2.36 | 8.57 / 2.01 | 475 | 13 | 283 / 384 | 26.9 % | 6 | 0 (0.00 %) · 0 | 867 · 26.91 · 18 |
| w|6|135 | лонг | 1.01 / ∞ / 9.34 / 1.25 | 3.87 / 1.01 | 843 | 28 | 1 088 / 1 216 | 19.9 % | 6 | 0 (0.00 %) · 0 | -772 · 0.47 · 19 |
| w|6|135 | шорт | 2.11 / ∞ / 18.26 / 3.09 | 7.82 / 2.11 | 505 | 13 | 283 / 342 | 30.0 % | 6 | 0 (0.00 %) · 0 | 624 · 8.28 · 15 |
| w|6|136 | лонг | 0.99 / ∞ / 5.14 / 2.47 | 2.87 / 0.99 | 908 | 29 | 1 022 / 1 150 | 22.2 % | 6 | 0 (0.00 %) · 0 | -565 · 0.55 · 18 |
| w|6|136 | шорт | ∞ / ∞ / 123.90 / 2.43 | 63.17 / 2.43 | 503 | 11 | 213 / 314 | 30.9 % | 6 | 0 (0.00 %) · 0 | 588 · 3.09 · 20 |
| w|6|137 | лонг | 0.84 / ∞ / 3.53 / 1.43 | 1.94 / 0.84 | 536 | 28 | 1 055 / 1 062 | 13.6 % | 6 | 0 (0.00 %) · 0 | -718 · 0.49 · 19 |
| w|6|137 | шорт | 104.80 / ∞ / 20.34 / 4.00 | 43.05 / 4.00 | 639 | 13 | 202 / 271 | 44.4 % | 6 | 0 (0.00 %) · 0 | 755 · ∞ · 15 |
| w|6|138 | лонг | 1.17 / ∞ / 12.07 / 1.37 | 4.87 / 1.17 | 942 | 28 | 837 / 965 | 25.3 % | 6 | 0 (0.00 %) · 0 | -923 · 0.36 · 18 |
| w|6|138 | шорт | 1.02 / ∞ / 132.94 / 3.29 | 45.75 / 1.02 | 438 | 12 | 283 / 342 | 27.6 % | 6 | 0 (0.00 %) · 0 | 541 · 3.18 · 19 |
| w|6|139 | лонг | 1.39 / ∞ / 3.42 / 1.58 | 2.13 / 1.39 | 725 | 27 | 837 / 965 | 18.4 % | 6 | 0 (0.00 %) · 0 | -529 · 0.56 · 19 |
| w|6|139 | шорт | 2.09 / ∞ / 16.68 / 4.65 | 7.81 / 2.09 | 543 | 13 | 283 / 342 | 27.4 % | 6 | 0 (0.00 %) · 0 | 786 · 16.05 · 17 |
| w|6|140 | лонг | 0.87 / ∞ / 6.88 / 1.48 | 3.08 / 0.87 | 782 | 28 | 1 032 / 1 159 | 19.0 % | 6 | 0 (0.00 %) · 0 | -282 · 0.71 · 17 |
| w|6|140 | шорт | ∞ / ∞ / ∞ / 2.86 | 2.86 / 2.86 | 550 | 12 | 196 / 347 | 32.5 % | 6 | 0 (0.00 %) · 0 | 706 · 14.51 · 18 |
| w|6|141 | лонг | 0.78 / ∞ / 3.32 / 2.50 | 2.20 / 0.78 | 654 | 26 | 1 098 / 1 226 | 15.4 % | 6 | 0 (0.00 %) · 0 | -414 · 0.60 · 18 |
| w|6|141 | шорт | 2.31 / ∞ / 17.73 / 3.07 | 7.70 / 2.31 | 549 | 13 | 283 / 344 | 36.9 % | 6 | 0 (0.00 %) · 0 | 337 · 2.36 · 13 |
| w|6|142 | лонг | 1.11 / ∞ / 7.74 / 1.33 | 3.40 / 1.11 | 883 | 29 | 837 / 965 | 24.3 % | 6 | 0 (0.00 %) · 0 | -287 · 0.71 · 18 |
| w|6|142 | шорт | 1.36 / ∞ / 183.44 / 4.07 | 62.96 / 1.36 | 588 | 14 | 283 / 342 | 29.6 % | 6 | 0 (0.00 %) · 0 | 659 · 13.61 · 16 |
| w|6|143 | лонг | 1.41 / ∞ / 4.81 / 1.79 | 2.67 / 1.41 | 916 | 28 | 763 / 891 | 25.6 % | 6 | 0 (0.00 %) · 0 | -355 · 0.64 · 18 |
| w|6|143 | шорт | 2.55 / ∞ / 26.03 / 56.53 | 28.37 / 2.55 | 687 | 14 | 283 / 344 | 38.4 % | 6 | 0 (0.00 %) · 0 | 612 · 2.83 · 20 |
| w|6|144 | лонг | 0.96 / ∞ / 7.59 / 2.49 | 3.68 / 0.96 | 889 | 28 | 1 121 / 1 165 | 21.5 % | 6 | 0 (0.00 %) · 0 | 13 · 1.02 · 17 |
| w|6|144 | шорт | ∞ / ∞ / 19.96 / 36.59 | 28.27 / 19.96 | 562 | 12 | 13 / 198 | 47.0 % | 6 | 0 (0.00 %) · 0 | 686 · 21.48 · 16 |
| w|6|145 | лонг | 1.18 / ∞ / 4.01 / 2.46 | 2.55 / 1.18 | 959 | 30 | 1 113 / 1 119 | 23.7 % | 6 | 0 (0.00 %) · 0 | -664 · 0.47 · 17 |
| w|6|145 | шорт | 1.77 / ∞ / 150.42 / 2.60 | 51.60 / 1.77 | 479 | 14 | 289 / 441 | 28.5 % | 6 | 0 (0.00 %) · 0 | 824 · 10.61 · 19 |
| w|6|146 | лонг | 0.78 / ∞ / 4.04 / 1.36 | 2.06 / 0.78 | 666 | 29 | 1 106 / 1 234 | 15.6 % | 6 | 0 (0.00 %) · 0 | -690 · 0.46 · 18 |
| w|6|146 | шорт | 1.57 / ∞ / ∞ / 3.75 | 2.66 / 1.57 | 531 | 13 | 289 / 441 | 24.4 % | 6 | 0 (0.00 %) · 0 | 479 · 6.58 · 16 |
| w|6|147 | лонг | 1.51 / ∞ / 4.37 / 1.61 | 2.49 / 1.51 | 847 | 28 | 753 / 881 | 21.9 % | 6 | 0 (0.00 %) · 0 | -229 · 0.76 · 18 |
| w|6|147 | шорт | 2.18 / ∞ / 23.23 / 65.31 | 30.24 / 2.18 | 618 | 13 | 283 / 344 | 36.6 % | 6 | 0 (0.00 %) · 0 | 557 · 2.98 · 17 |
| w|6|148 | лонг | 1.09 / ∞ / 3.93 / 1.48 | 2.16 / 1.09 | 871 | 30 | 1 032 / 1 159 | 21.1 % | 6 | 0 (0.00 %) · 0 | -783 · 0.44 · 18 |
| w|6|148 | шорт | 1.74 / ∞ / 163.57 / 3.45 | 56.25 / 1.74 | 530 | 13 | 289 / 441 | 29.7 % | 6 | 0 (0.00 %) · 0 | 526 · 3.12 · 18 |
| w|6|149 | лонг | 0.94 / ∞ / 5.33 / 1.59 | 2.62 / 0.94 | 839 | 28 | 1 106 / 1 234 | 19.7 % | 6 | 0 (0.00 %) · 0 | -801 · 0.45 · 21 |
| w|6|149 | шорт | 2.11 / ∞ / 16.80 / 3.36 | 7.42 / 2.11 | 497 | 13 | 283 / 344 | 25.0 % | 6 | 0 (0.00 %) · 0 | 583 · 2.75 · 21 |
| w|6|150 | лонг | 0.86 / ∞ / 3.49 / 1.97 | 2.11 / 0.86 | 834 | 29 | 1 111 / 1 131 | 20.5 % | 6 | 0 (0.00 %) · 0 | -701 · 0.42 · 18 |
| w|6|150 | шорт | 2.42 / ∞ / 19.40 / 53.70 | 25.17 / 2.42 | 601 | 13 | 283 / 344 | 35.6 % | 6 | 0 (0.00 %) · 0 | 601 · 8.01 · 15 |
| w|6|151 | лонг | 0.78 / ∞ / 5.70 / 2.05 | 2.84 / 0.78 | 723 | 27 | 1 098 / 1 226 | 18.3 % | 6 | 0 (0.00 %) · 0 | -133 · 0.83 · 17 |
| w|6|151 | шорт | 1.57 / ∞ / 162.31 / 3.47 | 55.78 / 1.57 | 496 | 12 | 289 / 441 | 22.7 % | 6 | 0 (0.00 %) · 0 | 445 · 6.19 · 14 |
| w|6|152 | лонг | 0.92 / ∞ / 4.17 / 1.55 | 2.21 / 0.92 | 687 | 27 | 1 108 / 1 253 | 15.9 % | 6 | 0 (0.00 %) · 0 | -660 · 0.54 · 22 |
| w|6|152 | шорт | ∞ / ∞ / 132.22 / 24.58 | 78.40 / 24.58 | 615 | 12 | 17 / 238 | 34.6 % | 6 | 0 (0.00 %) · 0 | 503 · 2.78 · 21 |
| w|6|153 | лонг | 1.04 / ∞ / 4.74 / 1.87 | 2.55 / 1.04 | 832 | 28 | 782 / 928 | 22.8 % | 6 | 0 (0.00 %) · 0 | -838 · 0.44 · 19 |
| w|6|153 | шорт | 2.31 / ∞ / 22.98 / 3.50 | 9.60 / 2.31 | 543 | 13 | 283 / 344 | 34.2 % | 6 | 0 (0.00 %) · 0 | 448 · 2.34 · 19 |
| w|6|154 | лонг | 0.93 / ∞ / 2.69 / 7.46 | 3.69 / 0.93 | 809 | 28 | 1 040 / 1 205 | 19.2 % | 6 | 0 (0.00 %) · 0 | -399 · 0.61 · 16 |
| w|6|154 | шорт | 2.55 / ∞ / 19.92 / 25.38 | 15.95 / 2.55 | 612 | 14 | 283 / 342 | 30.9 % | 6 | 0 (0.00 %) · 0 | 512 · 2.82 · 17 |
| w|6|155 | лонг | 1.07 / ∞ / 5.18 / 1.94 | 2.73 / 1.07 | 796 | 28 | 795 / 836 | 22.9 % | 6 | 0 (0.00 %) · 0 | -533 · 0.58 · 19 |
| w|6|155 | шорт | ∞ / ∞ / 152.23 / 3.05 | 77.64 / 3.05 | 602 | 13 | 213 / 414 | 34.9 % | 6 | 0 (0.00 %) · 0 | 673 · 21.10 · 16 |
| w|6|156 | лонг | 1.11 / ∞ / 3.09 / 4.87 | 3.03 / 1.11 | 917 | 28 | 786 / 805 | 26.1 % | 6 | 0 (0.00 %) · 0 | -116 · 0.85 · 17 |
| w|6|156 | шорт | 79.39 / ∞ / 130.05 / 3.13 | 70.86 / 3.13 | 527 | 12 | 196 / 407 | 24.9 % | 6 | 0 (0.00 %) · 0 | 735 · 9.58 · 18 |
| w|6|157 | лонг | 1.38 / ∞ / 8.84 / 1.80 | 4.01 / 1.38 | 925 | 27 | 837 / 965 | 24.8 % | 6 | 0 (0.00 %) · 0 | -881 · 0.41 · 19 |
| w|6|157 | шорт | 1.77 / ∞ / 165.43 / 3.56 | 56.92 / 1.77 | 529 | 12 | 289 / 441 | 29.7 % | 7 | 0 (0.00 %) · 0 | 676 · 3.40 · 21 |
| w|6|158 | лонг | 1.02 / ∞ / 4.41 / 2.43 | 2.62 / 1.02 | 854 | 28 | 837 / 965 | 22.9 % | 6 | 0 (0.00 %) · 0 | -785 · 0.45 · 19 |
| w|6|158 | шорт | 1.24 / ∞ / 17.64 / 3.87 | 7.59 / 1.24 | 478 | 14 | 289 / 441 | 21.9 % | 6 | 0 (0.00 %) · 0 | 589 · 3.37 · 17 |
| w|6|159 | лонг | 0.94 / ∞ / 2.84 / 1.29 | 1.69 / 0.94 | 629 | 28 | 1 040 / 1 168 | 15.2 % | 6 | 0 (0.00 %) · 0 | -637 · 0.48 · 17 |
| w|6|159 | шорт | 1.57 / ∞ / 20.33 / 2.95 | 8.29 / 1.57 | 499 | 13 | 283 / 471 | 22.3 % | 6 | 0 (0.00 %) · 0 | 692 · 14.25 · 16 |
| w|6|160 | лонг | 0.91 / ∞ / 4.56 / 1.84 | 2.44 / 0.91 | 833 | 30 | 1 098 / 1 226 | 19.6 % | 6 | 0 (0.00 %) · 0 | -788 · 0.44 · 20 |
| w|6|160 | шорт | 2.18 / ∞ / ∞ / 27.76 | 14.97 / 2.18 | 681 | 14 | 283 / 342 | 34.3 % | 6 | 0 (0.00 %) · 0 | 522 · 7.09 · 14 |
| w|6|161 | лонг | 0.90 / ∞ / 4.09 / 1.34 | 2.11 / 0.90 | 673 | 26 | 1 139 / 1 176 | 16.2 % | 6 | 0 (0.00 %) · 0 | -96 · 0.88 · 17 |
| w|6|161 | шорт | ∞ / ∞ / 22.62 / 3.48 | 13.05 / 3.48 | 662 | 13 | 196 / 272 | 35.9 % | 6 | 0 (0.00 %) · 0 | 682 · 21.38 · 17 |
| w|6|162 | лонг | 0.99 / ∞ / 3.10 / 1.43 | 1.84 / 0.99 | 685 | 29 | 1 088 / 1 216 | 16.2 % | 6 | 0 (0.00 %) · 0 | -592 · 0.51 · 18 |
| w|6|162 | шорт | 2.01 / ∞ / 14.61 / 67.54 | 28.05 / 2.01 | 580 | 13 | 283 / 344 | 29.2 % | 6 | 0 (0.00 %) · 0 | 688 · 9.02 · 16 |
| w|6|163 | лонг | 0.86 / ∞ / 3.17 / 1.35 | 1.79 / 0.86 | 617 | 28 | 1 022 / 1 150 | 15.1 % | 6 | 0 (0.00 %) · 0 | -258 · 0.73 · 18 |
| w|6|163 | шорт | 62.73 / ∞ / 15.02 / 29.45 | 35.73 / 15.02 | 607 | 13 | 34 / 344 | 38.2 % | 6 | 0 (0.00 %) · 0 | 545 · 3.20 · 16 |
| w|6|164 | лонг | 0.92 / ∞ / 2.89 / 2.59 | 2.13 / 0.92 | 775 | 30 | 1 060 / 1 223 | 18.2 % | 6 | 0 (0.00 %) · 0 | -1 077 · 0.35 · 18 |
| w|6|164 | шорт | 1.91 / ∞ / 16.79 / 44.34 | 21.01 / 1.91 | 484 | 11 | 283 / 342 | 24.4 % | 6 | 0 (0.00 %) · 0 | 673 · 8.85 · 18 |
| w|6|165 | лонг | 1.15 / ∞ / 3.50 / 2.50 | 2.39 / 1.15 | 821 | 28 | 1 032 / 1 159 | 19.0 % | 6 | 0 (0.00 %) · 0 | -998 · 0.41 · 20 |
| w|6|165 | шорт | ∞ / ∞ / ∞ / 3.50 | 3.50 / 3.50 | 658 | 13 | 196 / 271 | 42.7 % | 6 | 0 (0.00 %) · 0 | 422 · 2.26 · 20 |
| w|6|166 | лонг | 1.28 / ∞ / 3.05 / 5.37 | 3.23 / 1.28 | 995 | 28 | 837 / 965 | 26.7 % | 6 | 0 (0.00 %) · 0 | -408 · 0.59 · 16 |
| w|6|166 | шорт | 2.12 / ∞ / 135.54 / 3.28 | 46.98 / 2.12 | 506 | 13 | 283 / 388 | 30.2 % | 6 | 0 (0.00 %) · 0 | 807 · 4.25 · 20 |
| w|6|167 | лонг | 0.83 / ∞ / 3.98 / 2.25 | 2.36 / 0.83 | 739 | 28 | 1 098 / 1 226 | 17.4 % | 6 | 0 (0.00 %) · 0 | -1 046 · 0.38 · 21 |
| w|6|167 | шорт | 1.27 / ∞ / 189.37 / 3.78 | 64.81 / 1.27 | 569 | 14 | 283 / 342 | 33.8 % | 6 | 0 (0.00 %) · 0 | 477 · 2.69 · 18 |
| w|6|168 | лонг | 0.94 / ∞ / 4.16 / 2.18 | 2.43 / 0.94 | 809 | 29 | 1 031 / 1 158 | 19.6 % | 6 | 0 (0.00 %) · 0 | -301 · 0.71 · 19 |
| w|6|168 | шорт | 106.30 / ∞ / 18.51 / 61.23 | 62.01 / 18.51 | 649 | 13 | 13 / 238 | 36.5 % | 6 | 0 (0.00 %) · 0 | 381 · 2.14 · 19 |
| w|6|169 | лонг | 1.11 / ∞ / 7.57 / 1.73 | 3.47 / 1.11 | 955 | 28 | 1 032 / 1 159 | 22.6 % | 6 | 0 (0.00 %) · 0 | -585 · 0.53 · 17 |
| w|6|169 | шорт | 1.91 / ∞ / 21.37 / 3.49 | 8.92 / 1.91 | 554 | 14 | 283 / 344 | 34.9 % | 6 | 0 (0.00 %) · 0 | 827 · 10.64 · 20 |
| w|6|170 | лонг | 0.92 / ∞ / 7.30 / 1.41 | 3.21 / 0.92 | 783 | 30 | 1 088 / 1 216 | 19.4 % | 6 | 0 (0.00 %) · 0 | -477 · 0.60 · 19 |
| w|6|170 | шорт | 1.57 / ∞ / 140.05 / 26.50 | 56.04 / 1.57 | 575 | 14 | 289 / 441 | 30.6 % | 6 | 0 (0.00 %) · 0 | 438 · 2.31 · 16 |
| w|6|171 | лонг | 1.35 / ∞ / 5.58 / 2.68 | 3.20 / 1.35 | 959 | 28 | 763 / 891 | 26.8 % | 6 | 0 (0.00 %) · 0 | -165 · 0.78 · 16 |
| w|6|171 | шорт | ∞ / ∞ / 23.29 / 2.82 | 13.06 / 2.82 | 565 | 12 | 242 / 471 | 25.2 % | 6 | 0 (0.00 %) · 0 | 559 · 2.86 · 21 |
| w|6|172 | лонг | 0.85 / ∞ / 4.23 / 1.77 | 2.28 / 0.85 | 827 | 28 | 1 115 / 1 267 | 19.1 % | 6 | 0 (0.00 %) · 0 | -715 · 0.49 · 19 |
| w|6|172 | шорт | 2.14 / ∞ / 18.86 / 3.87 | 8.29 / 2.14 | 564 | 14 | 283 / 407 | 26.7 % | 6 | 0 (0.00 %) · 0 | 695 · 21.76 · 16 |
| w|6|173 | лонг | 1.25 / ∞ / 4.58 / 2.57 | 2.80 / 1.25 | 1 007 | 30 | 762 / 889 | 28.2 % | 6 | 0 (0.00 %) · 0 | -671 · 0.52 · 21 |
| w|6|173 | шорт | ∞ / ∞ / 17.56 / 24.31 | 20.94 / 17.56 | 544 | 12 | 34 / 238 | 30.7 % | 6 | 0 (0.00 %) · 0 | 514 · 16.35 · 14 |
| w|6|174 | лонг | 1.08 / ∞ / 2.80 / 1.50 | 1.80 / 1.08 | 658 | 28 | 1 032 / 1 159 | 16.0 % | 6 | 0 (0.00 %) · 0 | -569 · 0.54 · 19 |
| w|6|174 | шорт | ∞ / ∞ / 18.43 / 55.38 | 36.90 / 18.43 | 544 | 11 | 29 / 344 | 34.3 % | 6 | 0 (0.00 %) · 0 | 356 · 2.26 · 15 |
| w|6|175 | лонг | 0.90 / ∞ / 3.00 / 1.82 | 1.91 / 0.90 | 712 | 29 | 1 032 / 1 159 | 17.3 % | 6 | 0 (0.00 %) · 0 | -689 · 0.43 · 17 |
| w|6|175 | шорт | ∞ / ∞ / ∞ / 62.73 | 62.73 / 62.73 | 757 | 13 | 13 / 238 | 42.6 % | 6 | 0 (0.00 %) · 0 | 531 · 7.19 · 17 |
| w|6|176 | лонг | 0.85 / ∞ / 5.05 / 1.46 | 2.45 / 0.85 | 759 | 29 | 1 121 / 1 140 | 18.6 % | 6 | 0 (0.00 %) · 0 | -827 · 0.42 · 19 |
| w|6|176 | шорт | 2.07 / ∞ / 173.23 / 2.90 | 59.40 / 2.07 | 547 | 13 | 289 / 441 | 32.5 % | 6 | 0 (0.00 %) · 0 | 474 · 2.42 · 20 |
| w|6|177 | лонг | 1.09 / ∞ / 6.85 / 1.41 | 3.12 / 1.09 | 823 | 27 | 771 / 899 | 22.9 % | 6 | 0 (0.00 %) · 0 | -536 · 0.53 · 17 |
| w|6|177 | шорт | 2.09 / ∞ / 120.70 / 3.25 | 42.01 / 2.09 | 474 | 12 | 283 / 342 | 23.9 % | 6 | 0 (0.00 %) · 0 | 650 · 13.43 · 17 |
| w|6|178 | лонг | 0.79 / ∞ / 4.82 / 1.31 | 2.30 / 0.79 | 768 | 30 | 1 127 / 1 288 | 17.6 % | 6 | 0 (0.00 %) · 0 | -660 · 0.43 · 16 |
| w|6|178 | шорт | ∞ / ∞ / 21.35 / 25.79 | 23.57 / 21.35 | 692 | 13 | 17 / 344 | 34.8 % | 6 | 0 (0.00 %) · 0 | 786 · 24.47 · 17 |
| w|6|179 | лонг | 1.28 / ∞ / 7.40 / 3.50 | 4.06 / 1.28 | 970 | 27 | 829 / 957 | 26.1 % | 6 | 0 (0.00 %) · 0 | -488 · 0.59 · 19 |
| w|6|179 | шорт | 2.10 / ∞ / 19.56 / 3.40 | 8.35 / 2.10 | 535 | 13 | 289 / 445 | 24.4 % | 6 | 0 (0.00 %) · 0 | 436 · 2.55 · 19 |
| w|6|180 | лонг | 0.96 / ∞ / 4.80 / 4.75 | 3.50 / 0.96 | 869 | 27 | 1 031 / 1 158 | 21.1 % | 6 | 0 (0.00 %) · 0 | -403 · 0.60 · 17 |
| w|6|180 | шорт | 2.42 / ∞ / 21.15 / 3.84 | 9.14 / 2.42 | 572 | 13 | 283 / 344 | 36.0 % | 6 | 0 (0.00 %) · 0 | 596 · 7.95 · 16 |
| w|6|181 | лонг | 1.06 / ∞ / 6.84 / 2.29 | 3.39 / 1.06 | 959 | 30 | 1 098 / 1 226 | 22.6 % | 6 | 0 (0.00 %) · 0 | -1 094 · 0.35 · 19 |
| w|6|181 | шорт | 1.67 / ∞ / 17.76 / 47.87 | 22.43 / 1.67 | 485 | 12 | 283 / 344 | 24.4 % | 6 | 0 (0.00 %) · 0 | 772 · ∞ · 17 |
| w|6|182 | лонг | 1.09 / ∞ / 10.80 / 2.54 | 4.81 / 1.09 | 1 043 | 28 | 837 / 965 | 28.0 % | 6 | 0 (0.00 %) · 0 | -742 · 0.49 · 19 |
| w|6|182 | шорт | 2.18 / ∞ / 26.36 / 64.62 | 31.06 / 2.18 | 701 | 14 | 283 / 342 | 35.3 % | 6 | 0 (0.00 %) · 0 | 433 · 2.53 · 16 |
| w|6|183 | лонг | 0.90 / ∞ / 4.48 / 2.25 | 2.54 / 0.90 | 808 | 28 | 1 022 / 1 150 | 19.7 % | 6 | 0 (0.00 %) · 0 | -517 · 0.58 · 19 |
| w|6|183 | шорт | 1.77 / ∞ / 21.06 / 3.61 | 8.81 / 1.77 | 531 | 14 | 289 / 441 | 24.3 % | 6 | 0 (0.00 %) · 0 | 832 · 10.70 · 19 |
| w|6|184 | лонг | 1.07 / ∞ / 6.61 / 2.18 | 3.29 / 1.07 | 850 | 28 | 1 022 / 1 150 | 20.7 % | 6 | 0 (0.00 %) · 0 | -489 · 0.60 · 20 |
| w|6|184 | шорт | 2.01 / ∞ / 162.90 / 2.87 | 55.92 / 2.01 | 527 | 13 | 283 / 347 | 31.1 % | 6 | 0 (0.00 %) · 0 | 422 · 2.26 · 20 |
| w|6|185 | лонг | 1.09 / ∞ / 3.42 / 4.87 | 3.13 / 1.09 | 833 | 28 | 753 / 881 | 23.4 % | 6 | 0 (0.00 %) · 0 | -649 · 0.49 · 18 |
| w|6|185 | шорт | ∞ / ∞ / 22.34 / 3.63 | 12.98 / 3.63 | 610 | 13 | 213 / 445 | 27.9 % | 6 | 0 (0.00 %) · 0 | 287 · 2.02 · 15 |
| w|6|186 | лонг | 1.46 / ∞ / 3.90 / 2.70 | 2.68 / 1.46 | 871 | 29 | 753 / 881 | 24.5 % | 6 | 0 (0.00 %) · 0 | -572 · 0.51 · 18 |
| w|6|186 | шорт | ∞ / ∞ / 22.19 / 3.37 | 12.78 / 3.37 | 580 | 12 | 196 / 344 | 36.5 % | 6 | 0 (0.00 %) · 0 | 524 · 2.57 · 20 |
| w|6|187 | лонг | 0.94 / ∞ / 4.25 / 1.21 | 2.13 / 0.94 | 720 | 27 | 1 058 / 1 210 | 17.1 % | 6 | 0 (0.00 %) · 0 | -1 015 · 0.40 · 20 |
| w|6|187 | шорт | 1.67 / ∞ / 171.85 / 3.06 | 58.86 / 1.67 | 550 | 13 | 283 / 342 | 37.1 % | 6 | 0 (0.00 %) · 0 | 894 · 18.10 · 20 |
| w|6|188 | лонг | 1.41 / ∞ / 4.74 / 1.88 | 2.68 / 1.41 | 971 | 30 | 771 / 899 | 27.0 % | 6 | 0 (0.00 %) · 0 | -541 · 0.53 · 19 |
| w|6|188 | шорт | 1.60 / ∞ / 184.72 / 3.52 | 63.28 / 1.60 | 532 | 13 | 283 / 342 | 31.6 % | 6 | 0 (0.00 %) · 0 | 549 · 3.21 · 18 |
| w|6|189 | лонг | 0.98 / ∞ / 3.16 / 1.66 | 1.93 / 0.98 | 696 | 29 | 1 040 / 1 168 | 16.8 % | 6 | 0 (0.00 %) · 0 | -681 · 0.46 · 17 |
| w|6|189 | шорт | ∞ / ∞ / 17.45 / 2.92 | 10.19 / 2.92 | 508 | 12 | 196 / 445 | 23.2 % | 6 | 0 (0.00 %) · 0 | 417 · 2.48 · 18 |
| w|6|190 | лонг | 1.06 / ∞ / 4.15 / 5.05 | 3.42 / 1.06 | 920 | 30 | 1 097 / 1 224 | 21.1 % | 6 | 0 (0.00 %) · 0 | -381 · 0.62 · 17 |
| w|6|190 | шорт | 1.87 / ∞ / 126.07 / 2.84 | 43.59 / 1.87 | 465 | 12 | 283 / 445 | 21.2 % | 6 | 0 (0.00 %) · 0 | 594 · 7.93 · 17 |
| w|6|191 | лонг | 1.08 / ∞ / 5.11 / 1.55 | 2.58 / 1.08 | 852 | 28 | 842 / 849 | 24.3 % | 6 | 0 (0.00 %) · 0 | -132 · 0.82 · 15 |
| w|6|191 | шорт | 2.21 / ∞ / 14.73 / 22.95 | 13.30 / 2.21 | 515 | 11 | 283 / 344 | 25.9 % | 6 | 0 (0.00 %) · 0 | 757 · 23.60 · 17 |
| w|6|192 | лонг | 1.10 / ∞ / 4.13 / 1.66 | 2.29 / 1.10 | 789 | 29 | 1 088 / 1 216 | 18.6 % | 6 | 0 (0.00 %) · 0 | -612 · 0.49 · 17 |
| w|6|192 | шорт | 1.33 / ∞ / 29.45 / 2.54 | 11.11 / 1.33 | 538 | 13 | 289 / 441 | 24.7 % | 6 | 0 (0.00 %) · 0 | 522 · 2.74 · 19 |
| w|6|193 | лонг | 1.42 / ∞ / 4.72 / 3.58 | 3.24 / 1.42 | 1 053 | 29 | 842 / 849 | 29.3 % | 6 | 0 (0.00 %) · 0 | -653 · 0.48 · 19 |
| w|6|193 | шорт | 1.51 / ∞ / 18.83 / 3.59 | 7.97 / 1.51 | 492 | 13 | 289 / 441 | 27.6 % | 6 | 0 (0.00 %) · 0 | 649 · ∞ · 14 |
| w|6|194 | лонг | 1.16 / ∞ / 9.10 / 1.92 | 4.06 / 1.16 | 991 | 28 | 800 / 951 | 25.4 % | 6 | 0 (0.00 %) · 0 | -743 · 0.49 · 19 |
| w|6|194 | шорт | 1.60 / ∞ / ∞ / 3.48 | 2.54 / 1.60 | 496 | 12 | 283 / 407 | 23.4 % | 6 | 0 (0.00 %) · 0 | 548 · 7.40 · 16 |
| w|6|195 | лонг | 0.77 / ∞ / 4.65 / 1.86 | 2.43 / 0.77 | 715 | 27 | 1 118 / 1 277 | 16.4 % | 6 | 0 (0.00 %) · 0 | -661 · 0.43 · 17 |
| w|6|195 | шорт | 2.14 / ∞ / 17.12 / 59.98 | 26.41 / 2.14 | 586 | 13 | 283 / 344 | 29.5 % | 6 | 0 (0.00 %) · 0 | 527 · 16.75 · 15 |
| w|6|196 | лонг | 0.85 / ∞ / 7.06 / 6.67 | 4.86 / 0.85 | 1 028 | 29 | 1 097 / 1 224 | 24.2 % | 6 | 0 (0.00 %) · 0 | -978 · 0.42 · 21 |
| w|6|196 | шорт | 2.42 / ∞ / 19.84 / 2.93 | 8.40 / 2.42 | 537 | 14 | 283 / 342 | 27.1 % | 6 | 0 (0.00 %) · 0 | 615 · 3.18 · 18 |
| w|6|197 | лонг | 0.92 / ∞ / 6.94 / 1.45 | 3.10 / 0.92 | 814 | 29 | 1 106 / 1 234 | 19.1 % | 6 | 0 (0.00 %) · 0 | -812 · 0.46 · 19 |
| w|6|197 | шорт | 2.09 / ∞ / ∞ / 44.32 | 23.20 / 2.09 | 508 | 12 | 283 / 342 | 30.1 % | 6 | 0 (0.00 %) · 0 | 328 · 2.16 · 14 |
| w|6|198 | лонг | 1.06 / ∞ / 3.95 / 1.53 | 2.18 / 1.06 | 705 | 28 | 1 098 / 1 226 | 16.6 % | 6 | 0 (0.00 %) · 0 | -143 · 0.81 · 16 |
| w|6|198 | шорт | 2.66 / ∞ / 175.99 / 2.78 | 60.47 / 2.66 | 607 | 12 | 283 / 445 | 27.7 % | 6 | 0 (0.00 %) · 0 | 346 · 2.03 · 19 |
| w|6|199 | лонг | 1.23 / ∞ / 2.85 / 1.60 | 1.89 / 1.23 | 708 | 29 | 829 / 957 | 19.1 % | 6 | 0 (0.00 %) · 0 | -937 · 0.44 · 21 |
| w|6|199 | шорт | 1.67 / ∞ / 143.55 / 3.10 | 49.44 / 1.67 | 489 | 13 | 283 / 342 | 24.6 % | 6 | 0 (0.00 %) · 0 | 815 · 10.50 · 18 |
| w|6|999 | лонг | 1.01 / ∞ / 2.95 / 1.67 | 1.87 / 1.01 | 801 | 32 | 1 098 / 1 226 | 18.9 % | 6 | 0 (0.00 %) · 0 | -386 · 0.63 · 18 |
| w|6|999 | шорт | 2.97 / ∞ / 29.34 / 5.02 | 12.44 / 2.97 | 819 | 18 | 283 / 344 | 41.2 % | 6 | 0 (0.00 %) · 0 | 817 · 3.45 · 27 |
| w|7|999 | лонг | 1.18 / ∞ / 3.47 / 1.16 | 1.94 / 1.16 | 478 | 21 | 842 / 1 026 | 12.4 % | 6 | 0 (0.00 %) · 0 | -207 · 0.60 · 9 |
| w|7|999 | шорт | ∞ / ∞ / 21.82 / 3.22 | 12.52 / 3.22 | 488 | 9 | 196 / 344 | 25.8 % | 6 | 0 (0.00 %) · 0 | 367 · 2.48 · 13 |
| w|8|999 | лонг | 0.99 / ∞ / 4.68 / 1.86 | 2.51 / 0.99 | 397 | 15 | 698 / 792 | 11.7 % | 5 | 0 (0.00 %) · 0 | 12 · 1.04 · 8 |
| w|8|999 | шорт | ∞ / ∞ / ∞ / 0.52 | 0.52 / 0.52 | 229 | 5 | 196 / 253 | 17.6 % | 5 | 0 (0.00 %) · 0 | 29 · ∞ · 1 |
| w|9|0 | лонг | 0.92 / ∞ / 3.18 / 1.47 | 1.86 / 0.92 | 415 | 28 | 494 / 549 | 21.9 % | 6 | 0 (0.00 %) · 0 | -464 · 0.51 · 23 |
| w|9|0 | шорт | 1.29 / ∞ / 10.35 / 2.09 | 4.58 / 1.29 | 282 | 12 | 158 / 231 | 24.3 % | 6 | 0 (0.00 %) · 0 | 342 · 6.30 · 18 |
| w|9|1 | лонг | 1.22 / ∞ / 3.21 / 1.98 | 2.13 / 1.22 | 529 | 28 | 378 / 432 | 31.8 % | 6 | 0 (0.00 %) · 0 | -524 · 0.44 · 23 |
| w|9|1 | шорт | 1.08 / ∞ / 21.68 / 2.10 | 8.29 / 1.08 | 312 | 14 | 172 / 253 | 25.9 % | 6 | 0 (0.00 %) · 0 | 344 · 6.33 · 16 |
| w|9|2 | лонг | 0.72 / ∞ / 5.84 / 2.21 | 2.92 / 0.72 | 439 | 26 | 520 / 581 | 22.4 % | 6 | 0 (0.00 %) · 0 | -446 · 0.53 · 23 |
| w|9|2 | шорт | 1.72 / ∞ / 10.80 / 1.87 | 4.79 / 1.72 | 253 | 11 | 158 / 210 | 22.6 % | 6 | 0 (0.00 %) · 0 | 488 · 8.57 · 18 |
| w|9|3 | лонг | 1.26 / ∞ / 21.73 / 1.68 | 8.22 / 1.26 | 529 | 25 | 312 / 389 | 33.5 % | 6 | 0 (0.00 %) · 0 | -146 · 0.79 · 23 |
| w|9|3 | шорт | 20.09 / ∞ / 7.33 / 2.36 | 9.93 / 2.36 | 277 | 12 | 166 / 341 | 20.1 % | 6 | 0 (0.00 %) · 0 | 381 · 3.18 · 22 |
| w|9|4 | лонг | 1.13 / ∞ / 12.47 / 2.07 | 5.22 / 1.13 | 540 | 24 | 465 / 549 | 28.5 % | 6 | 0 (0.00 %) · 0 | -227 · 0.66 · 21 |
| w|9|4 | шорт | ∞ / ∞ / 27.76 / 1.78 | 14.77 / 1.78 | 367 | 13 | 148 / 352 | 26.1 % | 6 | 0 (0.00 %) · 0 | 399 · 7.19 · 17 |
| w|9|5 | лонг | 1.15 / ∞ / 7.22 / 2.60 | 3.66 / 1.15 | 583 | 26 | 465 / 479 | 33.1 % | 6 | 0 (0.00 %) · 0 | -266 · 0.67 · 23 |
| w|9|5 | шорт | 1.92 / ∞ / 9.48 / 15.43 | 8.94 / 1.92 | 297 | 12 | 158 / 210 | 26.5 % | 6 | 0 (0.00 %) · 0 | 310 · 5.81 · 14 |
| w|9|6 | лонг | 0.95 / ∞ / 3.60 / 1.83 | 2.13 / 0.95 | 426 | 26 | 492 / 545 | 22.5 % | 6 | 0 (0.00 %) · 0 | -301 · 0.63 · 23 |
| w|9|6 | шорт | ∞ / ∞ / 20.19 / 2.53 | 11.36 / 2.53 | 380 | 13 | 148 / 231 | 39.5 % | 6 | 0 (0.00 %) · 0 | 494 · 15.73 · 18 |
| w|9|7 | лонг | 1.07 / ∞ / 4.18 / 1.82 | 2.36 / 1.07 | 445 | 26 | 465 / 499 | 24.8 % | 6 | 0 (0.00 %) · 0 | -365 · 0.56 · 21 |
| w|9|7 | шорт | 1.29 / ∞ / 9.75 / 2.96 | 4.67 / 1.29 | 262 | 12 | 169 / 231 | 24.7 % | 6 | 0 (0.00 %) · 0 | 314 · 2.79 · 18 |
| w|9|8 | лонг | 1.12 / ∞ / 4.02 / 3.05 | 2.73 / 1.12 | 533 | 26 | 380 / 419 | 32.5 % | 6 | 0 (0.00 %) · 0 | -613 · 0.45 · 27 |
| w|9|8 | шорт | 2.07 / ∞ / 12.95 / 2.50 | 5.84 / 2.07 | 299 | 12 | 158 / 210 | 26.7 % | 6 | 0 (0.00 %) · 0 | 522 · 17.90 · 17 |
| w|9|9 | лонг | 0.93 / ∞ / 3.19 / 3.38 | 2.50 / 0.93 | 465 | 26 | 500 / 566 | 24.1 % | 6 | 0 (0.00 %) · 0 | -67 · 0.90 · 22 |
| w|9|9 | шорт | 1.29 / ∞ / 9.86 / 1.91 | 4.35 / 1.29 | 270 | 13 | 158 / 249 | 24.6 % | 6 | 0 (0.00 %) · 0 | 412 · 13.29 · 18 |
| w|9|10 | лонг | 1.23 / ∞ / 4.29 / 1.94 | 2.49 / 1.23 | 525 | 27 | 322 / 389 | 33.2 % | 6 | 0 (0.00 %) · 0 | -70 · 0.86 · 17 |
| w|9|10 | шорт | 2.27 / ∞ / 13.86 / 2.18 | 6.10 / 2.18 | 308 | 13 | 158 / 243 | 25.9 % | 6 | 0 (0.00 %) · 0 | 381 · 3.17 · 21 |
| w|9|11 | лонг | 1.15 / ∞ / 4.35 / 1.37 | 2.29 / 1.15 | 473 | 27 | 386 / 439 | 28.2 % | 6 | 0 (0.00 %) · 0 | -291 · 0.64 · 23 |
| w|9|11 | шорт | 1.39 / ∞ / 15.35 / 2.48 | 6.41 / 1.39 | 276 | 13 | 172 / 278 | 23.9 % | 6 | 0 (0.00 %) · 0 | 317 · 2.52 · 21 |
| w|9|12 | лонг | 1.13 / ∞ / 4.34 / 1.87 | 2.44 / 1.13 | 455 | 26 | 340 / 421 | 27.7 % | 6 | 0 (0.00 %) · 0 | -315 · 0.62 · 23 |
| w|9|12 | шорт | 1.61 / ∞ / 18.81 / 2.11 | 7.51 / 1.61 | 286 | 12 | 158 / 267 | 23.2 % | 6 | 0 (0.00 %) · 0 | 444 · 4.08 · 22 |
| w|9|13 | лонг | 1.28 / ∞ / 2.58 / 1.43 | 1.76 / 1.28 | 407 | 27 | 382 / 395 | 25.6 % | 6 | 0 (0.00 %) · 0 | -588 · 0.46 · 24 |
| w|9|13 | шорт | 1.78 / ∞ / 10.89 / 21.56 | 11.41 / 1.78 | 341 | 13 | 172 / 253 | 28.3 % | 6 | 0 (0.00 %) · 0 | 452 · 15.64 · 17 |
| w|9|14 | лонг | 0.96 / ∞ / 6.21 / 1.96 | 3.04 / 0.96 | 495 | 26 | 502 / 594 | 24.9 % | 6 | 0 (0.00 %) · 0 | -293 · 0.62 · 20 |
| w|9|14 | шорт | 20.83 / ∞ / 22.67 / 2.12 | 15.21 / 2.12 | 336 | 12 | 132 / 272 | 32.2 % | 6 | 0 (0.00 %) · 0 | 608 · 20.68 · 18 |
| w|9|15 | лонг | 1.05 / ∞ / 7.42 / 1.37 | 3.28 / 1.05 | 491 | 26 | 465 / 549 | 25.9 % | 6 | 0 (0.00 %) · 0 | -130 · 0.81 · 22 |
| w|9|15 | шорт | 1.39 / ∞ / 7.96 / 20.89 | 10.08 / 1.39 | 307 | 13 | 172 / 253 | 25.5 % | 6 | 0 (0.00 %) · 0 | 516 · 17.70 · 16 |
| w|9|16 | лонг | 0.92 / ∞ / 25.58 / 1.81 | 9.44 / 0.92 | 562 | 27 | 494 / 549 | 29.6 % | 6 | 0 (0.00 %) · 0 | -42 · 0.92 · 18 |
| w|9|16 | шорт | ∞ / ∞ / 13.15 / 2.00 | 7.58 / 2.00 | 289 | 11 | 148 / 296 | 26.5 % | 6 | 0 (0.00 %) · 0 | 336 · 2.92 · 19 |
| w|9|17 | лонг | 1.04 / ∞ / 4.35 / 1.43 | 2.27 / 1.04 | 429 | 28 | 478 / 549 | 22.6 % | 6 | 0 (0.00 %) · 0 | -483 · 0.49 · 23 |
| w|9|17 | шорт | 1.94 / ∞ / 7.95 / 2.29 | 4.06 / 1.94 | 277 | 12 | 158 / 243 | 23.3 % | 6 | 0 (0.00 %) · 0 | 243 · 2.39 · 18 |
| w|9|18 | лонг | 1.07 / ∞ / 6.12 / 1.63 | 2.94 / 1.07 | 485 | 26 | 486 / 504 | 26.8 % | 6 | 0 (0.00 %) · 0 | -556 · 0.43 · 24 |
| w|9|18 | шорт | 1.08 / ∞ / 7.94 / 1.57 | 3.53 / 1.08 | 213 | 12 | 172 / 253 | 21.2 % | 6 | 0 (0.00 %) · 0 | 457 · 3.19 · 25 |
| w|9|19 | лонг | 0.98 / ∞ / 6.92 / 1.39 | 3.10 / 0.98 | 443 | 25 | 400 / 431 | 26.6 % | 6 | 0 (0.00 %) · 0 | -395 · 0.60 · 27 |
| w|9|19 | шорт | 1.18 / ∞ / 27.41 / 2.71 | 10.44 / 1.18 | 285 | 12 | 172 / 253 | 23.6 % | 6 | 0 (0.00 %) · 0 | 301 · 3.09 · 17 |
| w|9|20 | лонг | 1.05 / ∞ / 4.65 / 2.10 | 2.60 / 1.05 | 526 | 28 | 482 / 535 | 28.1 % | 6 | 0 (0.00 %) · 0 | -70 · 0.87 · 19 |
| w|9|20 | шорт | 2.03 / ∞ / 13.46 / 2.64 | 6.04 / 2.03 | 298 | 13 | 158 / 278 | 25.8 % | 6 | 0 (0.00 %) · 0 | 246 · 2.40 · 17 |
| w|9|21 | лонг | 1.12 / ∞ / 17.31 / 1.79 | 6.74 / 1.12 | 516 | 25 | 465 / 479 | 29.3 % | 6 | 0 (0.00 %) · 0 | -365 · 0.56 · 21 |
| w|9|21 | шорт | 2.03 / ∞ / 9.61 / 17.29 | 9.64 / 2.03 | 327 | 12 | 158 / 210 | 32.1 % | 6 | 0 (0.00 %) · 0 | 414 · 2.98 · 20 |
| w|9|22 | лонг | 0.93 / ∞ / 8.06 / 2.06 | 3.69 / 0.93 | 533 | 26 | 465 / 469 | 30.7 % | 6 | 0 (0.00 %) · 0 | -273 · 0.66 · 23 |
| w|9|22 | шорт | 1.84 / ∞ / 8.28 / 2.55 | 4.22 / 1.84 | 287 | 14 | 181 / 319 | 21.5 % | 6 | 0 (0.00 %) · 0 | 570 · ∞ · 19 |
| w|9|23 | лонг | 1.19 / ∞ / 4.13 / 3.88 | 3.07 / 1.19 | 596 | 27 | 376 / 430 | 35.9 % | 6 | 0 (0.00 %) · 0 | -516 · 0.48 · 23 |
| w|9|23 | шорт | 1.87 / ∞ / 8.80 / 2.44 | 4.37 / 1.87 | 285 | 12 | 158 / 210 | 25.5 % | 6 | 0 (0.00 %) · 0 | 371 · 3.12 · 20 |
| w|9|24 | лонг | 1.31 / ∞ / 2.41 / 2.70 | 2.14 / 1.31 | 460 | 26 | 322 / 389 | 29.1 % | 6 | 0 (0.00 %) · 0 | -568 · 0.40 · 20 |
| w|9|24 | шорт | 1.84 / ∞ / 8.99 / 2.28 | 4.37 / 1.84 | 312 | 14 | 159 / 249 | 31.3 % | 6 | 0 (0.00 %) · 0 | 487 · 8.56 · 21 |
| w|9|25 | лонг | 0.86 / ∞ / 3.11 / 2.72 | 2.23 / 0.86 | 470 | 26 | 465 / 479 | 26.7 % | 6 | 0 (0.00 %) · 0 | -137 · 0.79 · 20 |
| w|9|25 | шорт | 2.18 / ∞ / 14.03 / 2.57 | 6.26 / 2.18 | 319 | 13 | 158 / 231 | 30.0 % | 6 | 0 (0.00 %) · 0 | 469 · 3.67 · 20 |
| w|9|26 | лонг | 1.04 / ∞ / 4.76 / 2.26 | 2.69 / 1.04 | 565 | 28 | 482 / 535 | 30.2 % | 6 | 0 (0.00 %) · 0 | -264 · 0.67 · 22 |
| w|9|26 | шорт | 1.68 / ∞ / 14.54 / 2.63 | 6.28 / 1.68 | 291 | 12 | 172 / 253 | 24.2 % | 6 | 0 (0.00 %) · 0 | 508 · 8.88 · 21 |
| w|9|27 | лонг | 0.91 / ∞ / 6.38 / 2.31 | 3.20 / 0.91 | 501 | 27 | 500 / 566 | 25.9 % | 6 | 0 (0.00 %) · 0 | -483 · 0.49 · 23 |
| w|9|27 | шорт | 16.23 / ∞ / 7.17 / 2.11 | 8.50 / 2.11 | 261 | 11 | 181 / 272 | 21.0 % | 6 | 0 (0.00 %) · 0 | 554 · 9.60 · 20 |
| w|9|28 | лонг | 0.86 / ∞ / 3.86 / 1.92 | 2.21 / 0.86 | 429 | 27 | 483 / 580 | 21.9 % | 6 | 0 (0.00 %) · 0 | -360 · 0.55 · 23 |
| w|9|28 | шорт | 20.83 / ∞ / 7.50 / 2.94 | 10.43 / 2.94 | 321 | 12 | 166 / 219 | 28.2 % | 6 | 0 (0.00 %) · 0 | 338 · 2.93 · 19 |
| w|9|29 | лонг | 1.06 / ∞ / 4.53 / 1.39 | 2.33 / 1.06 | 407 | 26 | 494 / 549 | 21.5 % | 6 | 0 (0.00 %) · 0 | -209 · 0.70 · 21 |
| w|9|29 | шорт | 1.73 / ∞ / 13.91 / 17.32 | 10.99 / 1.73 | 290 | 12 | 158 / 210 | 28.5 % | 6 | 0 (0.00 %) · 0 | 369 · 3.55 · 17 |
| w|9|30 | лонг | 0.98 / ∞ / 5.48 / 2.40 | 2.96 / 0.98 | 526 | 26 | 465 / 479 | 29.9 % | 6 | 0 (0.00 %) · 0 | -520 · 0.47 · 25 |
| w|9|30 | шорт | 1.39 / ∞ / 13.68 / 18.36 | 11.14 / 1.39 | 310 | 12 | 172 / 253 | 28.0 % | 6 | 0 (0.00 %) · 0 | 253 · 2.21 · 18 |
| w|9|31 | лонг | 0.94 / ∞ / 4.02 / 1.38 | 2.11 / 0.94 | 374 | 26 | 486 / 499 | 20.8 % | 6 | 0 (0.00 %) · 0 | -402 · 0.58 · 25 |
| w|9|31 | шорт | 1.94 / ∞ / 7.55 / 2.46 | 3.98 / 1.94 | 260 | 12 | 158 / 243 | 21.9 % | 6 | 0 (0.00 %) · 0 | 347 · 2.66 · 21 |
| w|9|32 | лонг | 0.85 / ∞ / 3.21 / 1.48 | 1.84 / 0.85 | 380 | 27 | 488 / 549 | 20.0 % | 6 | 0 (0.00 %) · 0 | -571 · 0.41 · 23 |
| w|9|32 | шорт | 1.90 / ∞ / 9.48 / 3.16 | 4.85 / 1.90 | 322 | 14 | 158 / 210 | 35.0 % | 6 | 0 (0.00 %) · 0 | 363 · 2.74 · 20 |
| w|9|33 | лонг | 0.97 / ∞ / 6.64 / 1.82 | 3.14 / 0.97 | 485 | 26 | 465 / 469 | 27.9 % | 6 | 0 (0.00 %) · 0 | -433 · 0.56 · 25 |
| w|9|33 | шорт | 1.87 / ∞ / 37.87 / 2.64 | 14.13 / 1.87 | 362 | 14 | 158 / 231 | 34.1 % | 6 | 0 (0.00 %) · 0 | 325 · 6.04 · 16 |
| w|9|34 | лонг | 0.80 / ∞ / 7.45 / 1.83 | 3.36 / 0.80 | 491 | 26 | 502 / 503 | 27.2 % | 6 | 0 (0.00 %) · 0 | -536 · 0.44 · 23 |
| w|9|34 | шорт | 1.40 / ∞ / 36.86 / 2.09 | 13.45 / 1.40 | 261 | 12 | 172 / 253 | 21.7 % | 6 | 0 (0.00 %) · 0 | 398 · 12.87 · 17 |
| w|9|35 | лонг | 1.03 / ∞ / 4.19 / 1.87 | 2.36 / 1.03 | 482 | 26 | 465 / 549 | 25.4 % | 6 | 0 (0.00 %) · 0 | -425 · 0.56 · 26 |
| w|9|35 | шорт | 2.15 / ∞ / 182.69 / 2.85 | 62.56 / 2.15 | 338 | 14 | 158 / 231 | 29.1 % | 6 | 0 (0.00 %) · 0 | 267 · 2.28 · 19 |
| w|9|36 | лонг | 1.17 / ∞ / 3.21 / 3.23 | 2.54 / 1.17 | 480 | 26 | 386 / 439 | 28.6 % | 6 | 0 (0.00 %) · 0 | -271 · 0.65 · 21 |
| w|9|36 | шорт | 1.40 / ∞ / 8.72 / 2.75 | 4.29 / 1.40 | 259 | 13 | 172 / 253 | 23.4 % | 6 | 0 (0.00 %) · 0 | 259 · 2.48 · 16 |
| w|9|37 | лонг | 0.85 / ∞ / 5.52 / 2.65 | 3.01 / 0.85 | 505 | 26 | 510 / 576 | 25.9 % | 6 | 0 (0.00 %) · 0 | -252 · 0.69 · 25 |
| w|9|37 | шорт | ∞ / ∞ / 7.83 / 3.21 | 5.52 / 3.21 | 312 | 12 | 132 / 209 | 34.0 % | 6 | 0 (0.00 %) · 0 | 521 · 17.88 · 17 |
| w|9|38 | лонг | 1.11 / ∞ / 6.34 / 4.07 | 3.84 / 1.11 | 575 | 26 | 312 / 389 | 36.4 % | 6 | 0 (0.00 %) · 0 | -525 · 0.44 · 22 |
| w|9|38 | шорт | 1.29 / ∞ / 28.78 / 2.87 | 10.98 / 1.29 | 317 | 13 | 158 / 243 | 26.7 % | 6 | 0 (0.00 %) · 0 | 364 · 6.64 · 15 |
| w|9|39 | лонг | 1.25 / ∞ / 3.72 / 2.26 | 2.41 / 1.25 | 491 | 25 | 376 / 449 | 28.9 % | 6 | 0 (0.00 %) · 0 | -389 · 0.51 · 20 |
| w|9|39 | шорт | 1.47 / ∞ / 16.30 / 2.57 | 6.78 / 1.47 | 275 | 12 | 172 / 253 | 22.8 % | 6 | 0 (0.00 %) · 0 | 415 · 7.45 · 17 |
| w|9|40 | лонг | 0.81 / ∞ / 6.99 / 2.62 | 3.47 / 0.81 | 580 | 28 | 483 / 520 | 31.5 % | 6 | 0 (0.00 %) · 0 | -524 · 0.44 · 23 |
| w|9|40 | шорт | 2.00 / ∞ / 23.93 / 2.35 | 9.43 / 2.00 | 356 | 14 | 172 / 253 | 32.2 % | 6 | 0 (0.00 %) · 0 | 371 · 3.12 · 22 |
| w|9|41 | лонг | 0.93 / ∞ / 6.87 / 3.25 | 3.68 / 0.93 | 556 | 26 | 488 / 549 | 29.3 % | 6 | 0 (0.00 %) · 0 | -249 · 0.69 · 24 |
| w|9|41 | шорт | 1.71 / ∞ / 16.10 / 2.04 | 6.61 / 1.71 | 336 | 14 | 158 / 247 | 28.2 % | 6 | 0 (0.00 %) · 0 | 381 · 6.92 · 17 |
| w|9|42 | лонг | 1.05 / ∞ / 6.96 / 4.17 | 4.06 / 1.05 | 638 | 26 | 378 / 432 | 38.4 % | 6 | 0 (0.00 %) · 0 | -310 · 0.61 · 21 |
| w|9|42 | шорт | 1.57 / ∞ / 7.62 / 2.61 | 3.93 / 1.57 | 273 | 13 | 172 / 253 | 24.7 % | 6 | 0 (0.00 %) · 0 | 415 · 7.44 · 18 |
| w|9|43 | лонг | 0.91 / ∞ / 2.67 / 1.43 | 1.67 / 0.91 | 363 | 26 | 492 / 545 | 19.2 % | 6 | 0 (0.00 %) · 0 | -271 · 0.67 · 22 |
| w|9|43 | шорт | 1.61 / ∞ / 9.78 / 1.68 | 4.35 / 1.61 | 236 | 12 | 172 / 267 | 19.1 % | 6 | 0 (0.00 %) · 0 | 474 · 8.36 · 20 |
| w|9|44 | лонг | 0.92 / ∞ / 4.11 / 1.46 | 2.16 / 0.92 | 418 | 27 | 488 / 549 | 22.0 % | 6 | 0 (0.00 %) · 0 | -438 · 0.45 · 20 |
| w|9|44 | шорт | ∞ / ∞ / 12.00 / 2.77 | 7.39 / 2.77 | 349 | 12 | 132 / 243 | 29.4 % | 6 | 0 (0.00 %) · 0 | 505 · 16.04 · 19 |
| w|9|45 | лонг | 1.23 / ∞ / 3.74 / 2.53 | 2.50 / 1.23 | 603 | 28 | 320 / 378 | 38.8 % | 6 | 0 (0.00 %) · 0 | -447 · 0.46 · 21 |
| w|9|45 | шорт | 16.23 / ∞ / 6.45 / 2.31 | 8.33 / 2.31 | 273 | 13 | 166 / 214 | 26.5 % | 6 | 0 (0.00 %) · 0 | 252 · 2.21 · 18 |
| w|9|46 | лонг | 1.02 / ∞ / 6.07 / 2.41 | 3.17 / 1.02 | 563 | 27 | 465 / 549 | 29.7 % | 6 | 0 (0.00 %) · 0 | -29 · 0.95 · 20 |
| w|9|46 | шорт | 2.00 / ∞ / 26.61 / 15.44 | 14.68 / 2.00 | 337 | 12 | 172 / 253 | 30.5 % | 6 | 0 (0.00 %) · 0 | 128 · 1.61 · 16 |
| w|9|47 | лонг | 1.27 / ∞ / 6.13 / 2.65 | 3.35 / 1.27 | 559 | 26 | 316 / 389 | 35.4 % | 6 | 0 (0.00 %) · 0 | -529 · 0.53 · 28 |
| w|9|47 | шорт | 1.84 / ∞ / 11.25 / 1.82 | 4.97 / 1.82 | 250 | 12 | 181 / 356 | 17.7 % | 6 | 0 (0.00 %) · 0 | 365 · 12.82 · 14 |
| w|9|48 | лонг | 0.94 / ∞ / 10.28 / 2.47 | 4.56 / 0.94 | 568 | 26 | 484 / 549 | 29.9 % | 6 | 0 (0.00 %) · 0 | -206 · 0.68 · 20 |
| w|9|48 | шорт | 1.29 / ∞ / 25.25 / 2.53 | 9.69 / 1.29 | 321 | 13 | 158 / 210 | 34.9 % | 6 | 0 (0.00 %) · 0 | 542 · 17.16 · 18 |
| w|9|49 | лонг | 1.34 / ∞ / 10.93 / 2.27 | 4.85 / 1.34 | 601 | 27 | 388 / 442 | 35.7 % | 6 | 0 (0.00 %) · 0 | -424 · 0.56 · 26 |
| w|9|49 | шорт | ∞ / ∞ / 18.65 / 2.67 | 10.66 / 2.67 | 334 | 12 | 132 / 206 | 30.0 % | 6 | 0 (0.00 %) · 0 | 579 · 9.99 · 22 |
| w|9|50 | лонг | 0.96 / ∞ / 4.13 / 2.67 | 2.59 / 0.96 | 501 | 27 | 465 / 549 | 26.4 % | 6 | 0 (0.00 %) · 0 | -169 · 0.76 · 22 |
| w|9|50 | шорт | 1.41 / ∞ / 9.92 / 1.83 | 4.39 / 1.41 | 283 | 13 | 181 / 290 | 26.2 % | 6 | 0 (0.00 %) · 0 | 453 · 8.04 · 17 |
| w|9|51 | лонг | 1.15 / ∞ / 5.34 / 1.51 | 2.67 / 1.15 | 436 | 27 | 465 / 549 | 23.0 % | 6 | 0 (0.00 %) · 0 | -511 · 0.47 · 22 |
| w|9|51 | шорт | ∞ / ∞ / 18.45 / 1.83 | 10.14 / 1.83 | 321 | 12 | 148 / 231 | 30.3 % | 6 | 0 (0.00 %) · 0 | 335 · 3.32 · 16 |
| w|9|52 | лонг | 1.03 / ∞ / 7.14 / 2.74 | 3.64 / 1.03 | 596 | 28 | 465 / 549 | 31.4 % | 6 | 0 (0.00 %) · 0 | -181 · 0.73 · 21 |
| w|9|52 | шорт | 2.08 / ∞ / 9.72 / 1.85 | 4.55 / 1.85 | 293 | 14 | 158 / 249 | 24.5 % | 6 | 0 (0.00 %) · 0 | 268 · 2.28 · 18 |
| w|9|53 | лонг | 1.05 / ∞ / 3.93 / 1.75 | 2.24 / 1.05 | 520 | 28 | 478 / 549 | 27.4 % | 6 | 0 (0.00 %) · 0 | -397 · 0.51 · 21 |
| w|9|53 | шорт | 1.78 / ∞ / 17.28 / 2.79 | 7.28 / 1.78 | 306 | 13 | 172 / 253 | 25.4 % | 6 | 0 (0.00 %) · 0 | 361 · 6.60 · 17 |
| w|9|54 | лонг | 0.98 / ∞ / 24.86 / 2.40 | 9.41 / 0.98 | 584 | 26 | 482 / 535 | 31.2 % | 6 | 0 (0.00 %) · 0 | -274 · 0.59 · 20 |
| w|9|54 | шорт | 20.83 / ∞ / 23.72 / 2.42 | 15.66 / 2.42 | 411 | 14 | 148 / 231 | 38.8 % | 6 | 0 (0.00 %) · 0 | 423 · 3.41 · 21 |
| w|9|55 | лонг | 1.15 / ∞ / 3.67 / 2.62 | 2.48 / 1.15 | 533 | 27 | 373 / 389 | 33.7 % | 6 | 0 (0.00 %) · 0 | -420 · 0.57 · 25 |
| w|9|55 | шорт | 1.79 / ∞ / 25.16 / 17.33 | 14.76 / 1.79 | 303 | 11 | 158 / 210 | 27.1 % | 6 | 0 (0.00 %) · 0 | 218 · 2.24 · 18 |
| w|9|56 | лонг | 0.99 / ∞ / 4.70 / 1.98 | 2.56 / 0.99 | 514 | 27 | 492 / 545 | 27.2 % | 6 | 0 (0.00 %) · 0 | -128 · 0.80 · 21 |
| w|9|56 | шорт | 1.84 / ∞ / 9.96 / 14.13 | 8.64 / 1.84 | 386 | 14 | 158 / 210 | 34.5 % | 6 | 0 (0.00 %) · 0 | 400 · 3.28 · 21 |
| w|9|57 | лонг | 1.14 / ∞ / 6.42 / 1.72 | 3.09 / 1.14 | 519 | 27 | 378 / 432 | 31.2 % | 6 | 0 (0.00 %) · 0 | -593 · 0.47 · 26 |
| w|9|57 | шорт | 1.71 / ∞ / 8.71 / 3.12 | 4.51 / 1.71 | 312 | 14 | 166 / 214 | 30.3 % | 6 | 0 (0.00 %) · 0 | 247 · 2.18 · 20 |
| w|9|58 | лонг | 0.88 / ∞ / 3.98 / 1.54 | 2.13 / 0.88 | 432 | 27 | 483 / 580 | 22.0 % | 6 | 0 (0.00 %) · 0 | -67 · 0.86 · 18 |
| w|9|58 | шорт | 1.72 / ∞ / 9.02 / 16.88 | 9.21 / 1.72 | 328 | 12 | 158 / 210 | 32.2 % | 6 | 0 (0.00 %) · 0 | 612 · 20.82 · 18 |
| w|9|59 | лонг | 1.01 / ∞ / 4.41 / 1.88 | 2.43 / 1.01 | 505 | 27 | 492 / 545 | 26.7 % | 6 | 0 (0.00 %) · 0 | -237 · 0.71 · 24 |
| w|9|59 | шорт | ∞ / ∞ / 23.25 / 2.11 | 12.68 / 2.11 | 310 | 12 | 132 / 225 | 29.5 % | 6 | 0 (0.00 %) · 0 | 346 · 3.40 · 18 |
| w|9|60 | лонг | 0.99 / ∞ / 3.71 / 1.20 | 1.97 / 0.99 | 381 | 28 | 492 / 545 | 20.2 % | 6 | 0 (0.00 %) · 0 | -376 · 0.53 · 22 |
| w|9|60 | шорт | 1.94 / ∞ / 8.88 / 1.99 | 4.27 / 1.94 | 299 | 13 | 181 / 272 | 24.0 % | 6 | 0 (0.00 %) · 0 | 411 · 3.31 · 20 |
| w|9|61 | лонг | 1.11 / ∞ / 3.22 / 1.29 | 1.87 / 1.11 | 452 | 28 | 340 / 430 | 27.2 % | 6 | 0 (0.00 %) · 0 | -341 · 0.59 · 23 |
| w|9|61 | шорт | ∞ / ∞ / 8.80 / 3.09 | 5.94 / 3.09 | 362 | 12 | 132 / 201 | 40.1 % | 6 | 0 (0.00 %) · 0 | 329 · 2.88 · 21 |
| w|9|62 | лонг | 1.10 / ∞ / 6.03 / 1.75 | 2.96 / 1.10 | 498 | 28 | 478 / 549 | 26.2 % | 6 | 0 (0.00 %) · 0 | -356 · 0.57 · 22 |
| w|9|62 | шорт | 13.70 / ∞ / 14.43 / 3.30 | 10.48 / 3.30 | 331 | 13 | 132 / 206 | 29.8 % | 6 | 0 (0.00 %) · 0 | 338 · 6.24 · 17 |
| w|9|63 | лонг | 1.39 / ∞ / 4.13 / 1.75 | 2.42 / 1.39 | 543 | 27 | 322 / 389 | 34.4 % | 6 | 0 (0.00 %) · 0 | -517 · 0.46 · 25 |
| w|9|63 | шорт | 1.61 / ∞ / 19.37 / 2.91 | 7.96 / 1.61 | 332 | 13 | 158 / 210 | 29.6 % | 6 | 0 (0.00 %) · 0 | 382 · ∞ · 15 |
| w|9|64 | лонг | 1.32 / ∞ / 4.69 / 2.40 | 2.80 / 1.32 | 602 | 28 | 306 / 389 | 38.1 % | 6 | 0 (0.00 %) · 0 | -362 · 0.57 · 24 |
| w|9|64 | шорт | 2.38 / ∞ / 7.39 / 2.88 | 4.22 / 2.38 | 293 | 12 | 158 / 210 | 28.8 % | 6 | 0 (0.00 %) · 0 | 340 · 2.63 · 22 |
| w|9|65 | лонг | 0.97 / ∞ / 3.08 / 1.36 | 1.80 / 0.97 | 344 | 26 | 484 / 549 | 18.1 % | 6 | 0 (0.00 %) · 0 | -418 · 0.56 · 24 |
| w|9|65 | шорт | ∞ / ∞ / 47.28 / 2.63 | 24.95 / 2.63 | 358 | 12 | 132 / 206 | 32.2 % | 6 | 0 (0.00 %) · 0 | 284 · 2.62 · 19 |
| w|9|66 | лонг | 0.90 / ∞ / 3.92 / 1.81 | 2.21 / 0.90 | 452 | 26 | 465 / 492 | 25.3 % | 6 | 0 (0.00 %) · 0 | -480 · 0.50 · 22 |
| w|9|66 | шорт | 1.83 / ∞ / 19.90 / 17.83 | 13.19 / 1.83 | 342 | 12 | 158 / 210 | 30.6 % | 6 | 0 (0.00 %) · 0 | 279 · 2.93 · 16 |
| w|9|67 | лонг | 1.13 / ∞ / 4.06 / 1.96 | 2.39 / 1.13 | 511 | 27 | 378 / 445 | 30.2 % | 6 | 0 (0.00 %) · 0 | -549 · 0.42 · 22 |
| w|9|67 | шорт | 1.61 / ∞ / 10.72 / 2.31 | 4.88 / 1.61 | 303 | 13 | 158 / 290 | 23.7 % | 6 | 0 (0.00 %) · 0 | 352 · 2.69 · 20 |
| w|9|68 | лонг | 1.03 / ∞ / 4.86 / 1.51 | 2.47 / 1.03 | 481 | 27 | 465 / 469 | 27.6 % | 6 | 0 (0.00 %) · 0 | -243 · 0.64 · 20 |
| w|9|68 | шорт | 1.84 / ∞ / 12.25 / 7.50 | 7.19 / 1.84 | 321 | 12 | 158 / 210 | 31.5 % | 6 | 0 (0.00 %) · 0 | 201 · 1.96 · 19 |
| w|9|69 | лонг | 1.11 / ∞ / 6.15 / 1.52 | 2.93 / 1.11 | 516 | 26 | 391 / 429 | 31.1 % | 6 | 0 (0.00 %) · 0 | -237 · 0.65 · 22 |
| w|9|69 | шорт | ∞ / ∞ / 21.78 / 3.22 | 12.50 / 3.22 | 403 | 14 | 132 / 201 | 40.2 % | 6 | 0 (0.00 %) · 0 | 339 · 3.35 · 18 |
| w|9|70 | лонг | 1.01 / ∞ / 3.56 / 2.11 | 2.22 / 1.01 | 449 | 27 | 492 / 545 | 23.8 % | 6 | 0 (0.00 %) · 0 | -323 · 0.60 · 21 |
| w|9|70 | шорт | 20.83 / ∞ / 19.78 / 2.95 | 14.52 / 2.95 | 379 | 13 | 148 / 231 | 35.7 % | 6 | 0 (0.00 %) · 0 | 218 · 2.05 · 19 |
| w|9|71 | лонг | 1.08 / ∞ / 5.74 / 1.75 | 2.85 / 1.08 | 503 | 25 | 386 / 439 | 30.0 % | 6 | 0 (0.00 %) · 0 | -394 · 0.51 · 21 |
| w|9|71 | шорт | 1.84 / ∞ / 24.65 / 21.44 | 15.98 / 1.84 | 354 | 12 | 158 / 210 | 31.6 % | 6 | 0 (0.00 %) · 0 | 451 · 8.00 · 19 |
| w|9|72 | лонг | 1.27 / ∞ / 7.74 / 2.66 | 3.89 / 1.27 | 604 | 27 | 320 / 373 | 39.1 % | 6 | 0 (0.00 %) · 0 | -344 · 0.57 · 22 |
| w|9|72 | шорт | ∞ / ∞ / 12.60 / 9.81 | 11.21 / 9.81 | 310 | 10 | 19 / 185 | 29.0 % | 6 | 0 (0.00 %) · 0 | 200 · 2.39 · 15 |
| w|9|73 | лонг | 1.29 / ∞ / 5.94 / 1.68 | 2.97 / 1.29 | 469 | 26 | 322 / 389 | 29.7 % | 6 | 0 (0.00 %) · 0 | -381 · 0.59 · 24 |
| w|9|73 | шорт | 2.07 / ∞ / 104.45 / 2.17 | 36.23 / 2.07 | 317 | 12 | 158 / 243 | 26.7 % | 6 | 0 (0.00 %) · 0 | 301 · 2.72 · 20 |
| w|9|74 | лонг | 0.94 / ∞ / 3.67 / 1.84 | 2.15 / 0.94 | 439 | 27 | 484 / 549 | 23.2 % | 6 | 0 (0.00 %) · 0 | -595 · 0.46 · 24 |
| w|9|74 | шорт | 1.52 / ∞ / 16.21 / 2.90 | 6.88 / 1.52 | 301 | 13 | 158 / 210 | 26.9 % | 6 | 0 (0.00 %) · 0 | 371 · 3.12 · 20 |
| w|9|75 | лонг | 0.96 / ∞ / 7.32 / 3.12 | 3.80 / 0.96 | 549 | 26 | 465 / 479 | 31.2 % | 6 | 0 (0.00 %) · 0 | -327 · 0.61 · 23 |
| w|9|75 | шорт | 1.87 / ∞ / 43.33 / 2.90 | 16.04 / 1.87 | 341 | 14 | 158 / 210 | 30.4 % | 6 | 0 (0.00 %) · 0 | 336 · 2.91 · 18 |
| w|9|76 | лонг | 0.88 / ∞ / 4.19 / 1.67 | 2.24 / 0.88 | 468 | 27 | 506 / 580 | 23.9 % | 6 | 0 (0.00 %) · 0 | -284 · 0.64 · 21 |
| w|9|76 | шорт | 1.84 / ∞ / 35.70 / 2.18 | 13.24 / 1.84 | 298 | 12 | 158 / 210 | 32.4 % | 6 | 0 (0.00 %) · 0 | 416 · 13.39 · 18 |
| w|9|77 | лонг | 0.95 / ∞ / 5.12 / 5.15 | 3.74 / 0.95 | 654 | 28 | 465 / 479 | 37.2 % | 6 | 0 (0.00 %) · 0 | -459 · 0.52 · 23 |
| w|9|77 | шорт | 1.18 / ∞ / 40.85 / 2.42 | 14.82 / 1.18 | 276 | 12 | 172 / 267 | 22.3 % | 6 | 0 (0.00 %) · 0 | 402 · 7.24 · 18 |
| w|9|78 | лонг | 0.95 / ∞ / 3.92 / 2.54 | 2.47 / 0.95 | 479 | 25 | 486 / 504 | 26.5 % | 6 | 0 (0.00 %) · 0 | -448 · 0.54 · 24 |
| w|9|78 | шорт | 1.39 / ∞ / 8.76 / 1.68 | 3.95 / 1.39 | 236 | 13 | 172 / 296 | 21.6 % | 6 | 0 (0.00 %) · 0 | 422 · 3.41 · 21 |
| w|9|79 | лонг | 0.98 / ∞ / 3.55 / 1.37 | 1.97 / 0.98 | 425 | 28 | 494 / 549 | 22.4 % | 6 | 0 (0.00 %) · 0 | -117 · 0.77 · 18 |
| w|9|79 | шорт | 2.06 / ∞ / 14.20 / 2.53 | 6.26 / 2.06 | 315 | 12 | 158 / 210 | 28.1 % | 6 | 0 (0.00 %) · 0 | 449 · 7.96 · 18 |
| w|9|80 | лонг | 1.19 / ∞ / 99.92 / 2.81 | 34.64 / 1.19 | 601 | 25 | 386 / 439 | 35.8 % | 6 | 0 (0.00 %) · 0 | -365 · 0.55 · 23 |
| w|9|80 | шорт | 2.61 / ∞ / 22.10 / 2.07 | 8.93 / 2.07 | 316 | 13 | 158 / 328 | 23.3 % | 6 | 0 (0.00 %) · 0 | 199 · 1.95 · 16 |
| w|9|81 | лонг | 1.30 / ∞ / 4.75 / 2.37 | 2.81 / 1.30 | 588 | 26 | 314 / 374 | 38.0 % | 6 | 0 (0.00 %) · 0 | -420 · 0.56 · 26 |
| w|9|81 | шорт | 1.08 / ∞ / 10.40 / 2.19 | 4.56 / 1.08 | 264 | 13 | 172 / 253 | 26.3 % | 6 | 0 (0.00 %) · 0 | 394 · 3.25 · 20 |
| w|9|82 | лонг | 1.12 / ∞ / 4.92 / 2.37 | 2.80 / 1.12 | 554 | 26 | 340 / 430 | 33.4 % | 6 | 0 (0.00 %) · 0 | -609 · 0.45 · 25 |
| w|9|82 | шорт | ∞ / ∞ / 11.25 / 18.21 | 14.73 / 11.25 | 383 | 12 | 37 / 209 | 34.3 % | 6 | 0 (0.00 %) · 0 | 480 · 15.32 · 20 |
| w|9|83 | лонг | 0.96 / ∞ / 6.20 / 1.20 | 2.79 / 0.96 | 407 | 27 | 483 / 500 | 22.6 % | 6 | 0 (0.00 %) · 0 | -427 · 0.48 · 21 |
| w|9|83 | шорт | 1.18 / ∞ / 7.32 / 2.48 | 3.66 / 1.18 | 235 | 13 | 172 / 253 | 19.5 % | 6 | 0 (0.00 %) · 0 | 533 · 9.27 · 22 |
| w|9|84 | лонг | 0.92 / ∞ / 23.82 / 2.00 | 8.91 / 0.92 | 509 | 26 | 483 / 510 | 27.9 % | 6 | 0 (0.00 %) · 0 | -527 · 0.45 · 23 |
| w|9|84 | шорт | 2.48 / ∞ / 16.07 / 20.05 | 12.87 / 2.48 | 362 | 13 | 158 / 210 | 35.5 % | 6 | 0 (0.00 %) · 0 | 307 · 2.75 · 19 |
| w|9|85 | лонг | 0.98 / ∞ / 5.87 / 1.76 | 2.87 / 0.98 | 493 | 26 | 406 / 472 | 28.3 % | 6 | 0 (0.00 %) · 0 | -358 · 0.55 · 22 |
| w|9|85 | шорт | 1.18 / ∞ / 15.52 / 2.48 | 6.40 / 1.18 | 329 | 13 | 163 / 210 | 32.3 % | 6 | 0 (0.00 %) · 0 | 413 · 3.36 · 23 |
| w|9|86 | лонг | 1.22 / ∞ / 6.38 / 2.51 | 3.37 / 1.22 | 597 | 27 | 388 / 442 | 35.5 % | 6 | 0 (0.00 %) · 0 | -516 · 0.48 · 23 |
| w|9|86 | шорт | 1.18 / ∞ / 9.35 / 2.17 | 4.24 / 1.18 | 272 | 13 | 178 / 253 | 24.6 % | 6 | 0 (0.00 %) · 0 | 401 · 7.22 · 18 |
| w|9|87 | лонг | 1.29 / ∞ / 7.01 / 4.91 | 4.40 / 1.29 | 666 | 27 | 386 / 439 | 39.7 % | 6 | 0 (0.00 %) · 0 | -476 · 0.51 · 23 |
| w|9|87 | шорт | 1.50 / ∞ / 9.38 / 2.97 | 4.62 / 1.50 | 296 | 13 | 158 / 231 | 27.9 % | 6 | 0 (0.00 %) · 0 | 253 · 2.45 · 17 |
| w|9|88 | лонг | 0.95 / ∞ / 6.94 / 2.02 | 3.30 / 0.95 | 572 | 28 | 494 / 549 | 30.1 % | 6 | 0 (0.00 %) · 0 | -163 · 0.77 · 22 |
| w|9|88 | шорт | 1.78 / ∞ / 24.11 / 2.75 | 9.55 / 1.78 | 329 | 13 | 172 / 253 | 27.3 % | 6 | 0 (0.00 %) · 0 | 479 · 8.44 · 19 |
| w|9|89 | лонг | 1.04 / ∞ / 4.43 / 1.76 | 2.41 / 1.04 | 553 | 30 | 465 / 549 | 29.1 % | 6 | 0 (0.00 %) · 0 | -284 · 0.65 · 23 |
| w|9|89 | шорт | 2.15 / ∞ / 12.35 / 1.57 | 5.36 / 1.57 | 282 | 12 | 158 / 231 | 29.3 % | 6 | 0 (0.00 %) · 0 | 414 · ∞ · 12 |
| w|9|90 | лонг | 1.17 / ∞ / 7.99 / 1.72 | 3.62 / 1.17 | 569 | 28 | 465 / 549 | 30.0 % | 6 | 0 (0.00 %) · 0 | -601 · 0.38 · 22 |
| w|9|90 | шорт | 1.72 / ∞ / 10.82 / 2.47 | 5.00 / 1.72 | 309 | 13 | 158 / 210 | 30.3 % | 6 | 0 (0.00 %) · 0 | 364 · 3.52 · 18 |
| w|9|91 | лонг | 1.03 / ∞ / 3.31 / 1.99 | 2.11 / 1.03 | 475 | 27 | 488 / 549 | 25.0 % | 6 | 0 (0.00 %) · 0 | -300 · 0.62 · 20 |
| w|9|91 | шорт | 2.48 / ∞ / 31.54 / 11.40 | 15.14 / 2.48 | 409 | 14 | 158 / 210 | 36.5 % | 6 | 0 (0.00 %) · 0 | 393 · 12.72 · 17 |
| w|9|92 | лонг | 0.93 / ∞ / 3.24 / 3.23 | 2.47 / 0.93 | 498 | 27 | 494 / 549 | 26.3 % | 6 | 0 (0.00 %) · 0 | -514 · 0.47 · 25 |
| w|9|92 | шорт | 1.84 / ∞ / 9.81 / 2.67 | 4.77 / 1.84 | 329 | 14 | 158 / 243 | 27.7 % | 6 | 0 (0.00 %) · 0 | 307 · 3.12 · 18 |
| w|9|93 | лонг | 1.33 / ∞ / 3.96 / 2.20 | 2.50 / 1.33 | 535 | 25 | 320 / 373 | 34.6 % | 6 | 0 (0.00 %) · 0 | -445 · 0.46 · 21 |
| w|9|93 | шорт | ∞ / ∞ / 16.91 / 3.15 | 10.03 / 3.15 | 389 | 13 | 132 / 206 | 35.0 % | 6 | 0 (0.00 %) · 0 | 358 · 3.04 · 19 |
| w|9|94 | лонг | 1.01 / ∞ / 6.72 / 1.93 | 3.22 / 1.01 | 497 | 26 | 465 / 570 | 25.6 % | 6 | 0 (0.00 %) · 0 | -147 · 0.78 · 23 |
| w|9|94 | шорт | 1.52 / ∞ / 55.13 / 2.30 | 19.65 / 1.52 | 331 | 12 | 158 / 267 | 26.8 % | 6 | 0 (0.00 %) · 0 | 371 · 3.57 · 16 |
| w|9|95 | лонг | 1.01 / ∞ / 5.37 / 2.02 | 2.80 / 1.01 | 543 | 28 | 465 / 465 | 31.4 % | 6 | 0 (0.00 %) · 0 | -481 · 0.51 · 24 |
| w|9|95 | шорт | 1.72 / ∞ / 13.99 / 2.04 | 5.92 / 1.72 | 319 | 14 | 178 / 253 | 26.5 % | 6 | 0 (0.00 %) · 0 | 434 · 13.94 · 19 |
| w|9|96 | лонг | 0.87 / ∞ / 5.27 / 4.46 | 3.54 / 0.87 | 556 | 26 | 512 / 587 | 28.2 % | 6 | 0 (0.00 %) · 0 | -462 · 0.51 · 22 |
| w|9|96 | шорт | 1.72 / ∞ / 8.40 / 19.80 | 9.97 / 1.72 | 332 | 12 | 158 / 210 | 29.6 % | 6 | 0 (0.00 %) · 0 | 227 · 2.29 · 18 |
| w|9|97 | лонг | 0.96 / ∞ / 7.39 / 2.08 | 3.47 / 0.96 | 585 | 28 | 494 / 549 | 30.8 % | 6 | 0 (0.00 %) · 0 | -271 · 0.60 · 19 |
| w|9|97 | шорт | 2.13 / ∞ / 7.03 / 2.36 | 3.84 / 2.13 | 264 | 13 | 158 / 210 | 25.9 % | 6 | 0 (0.00 %) · 0 | 362 · 2.73 · 21 |
| w|9|98 | лонг | 0.96 / ∞ / 5.38 / 1.35 | 2.56 / 0.96 | 440 | 28 | 465 / 549 | 23.2 % | 6 | 0 (0.00 %) · 0 | -499 · 0.48 · 22 |
| w|9|98 | шорт | 1.50 / ∞ / 9.61 / 1.99 | 4.37 / 1.50 | 253 | 12 | 158 / 314 | 19.0 % | 6 | 0 (0.00 %) · 0 | 258 · 2.79 · 14 |
| w|9|99 | лонг | 0.80 / ∞ / 3.89 / 3.08 | 2.59 / 0.80 | 465 | 25 | 483 / 580 | 23.7 % | 6 | 0 (0.00 %) · 0 | -467 · 0.52 · 24 |
| w|9|99 | шорт | 1.72 / ∞ / 13.64 / 2.91 | 6.09 / 1.72 | 325 | 13 | 163 / 210 | 35.4 % | 6 | 0 (0.00 %) · 0 | 334 · 6.19 · 16 |
| w|9|100 | лонг | 1.22 / ∞ / 2.67 / 2.24 | 2.05 / 1.22 | 445 | 26 | 322 / 389 | 28.2 % | 6 | 0 (0.00 %) · 0 | -291 · 0.65 · 25 |
| w|9|100 | шорт | 2.19 / ∞ / 7.88 / 2.67 | 4.25 / 2.19 | 289 | 14 | 158 / 210 | 25.8 % | 6 | 0 (0.00 %) · 0 | 282 · 2.35 · 21 |
| w|9|101 | лонг | 0.97 / ∞ / 7.21 / 2.01 | 3.40 / 0.97 | 538 | 25 | 406 / 483 | 30.5 % | 6 | 0 (0.00 %) · 0 | -454 · 0.54 · 25 |
| w|9|101 | шорт | ∞ / ∞ / 13.62 / 15.77 | 14.70 / 13.62 | 420 | 13 | 19 / 185 | 39.3 % | 6 | 0 (0.00 %) · 0 | 361 · 3.06 · 19 |
| w|9|102 | лонг | 1.21 / ∞ / 4.26 / 1.80 | 2.42 / 1.21 | 506 | 28 | 378 / 432 | 30.4 % | 6 | 0 (0.00 %) · 0 | -462 · 0.52 · 23 |
| w|9|102 | шорт | ∞ / ∞ / 17.53 / 22.85 | 20.19 / 17.53 | 381 | 12 | 19 / 185 | 35.6 % | 6 | 0 (0.00 %) · 0 | 256 · 2.46 · 17 |
| w|9|103 | лонг | 0.95 / ∞ / 5.23 / 1.84 | 2.67 / 0.95 | 525 | 27 | 506 / 587 | 26.6 % | 6 | 0 (0.00 %) · 0 | -364 · 0.56 · 22 |
| w|9|103 | шорт | 1.18 / ∞ / 51.34 / 18.71 | 23.74 / 1.18 | 368 | 12 | 158 / 210 | 32.9 % | 6 | 0 (0.00 %) · 0 | 396 · 3.26 · 20 |
| w|9|104 | лонг | 1.01 / ∞ / 4.40 / 2.84 | 2.75 / 1.01 | 478 | 25 | 465 / 479 | 27.2 % | 6 | 0 (0.00 %) · 0 | -249 · 0.64 · 22 |
| w|9|104 | шорт | 1.18 / ∞ / 8.07 / 2.60 | 3.95 / 1.18 | 276 | 14 | 172 / 328 | 20.4 % | 6 | 0 (0.00 %) · 0 | 428 · ∞ · 16 |
| w|9|105 | лонг | 1.00 / ∞ / 6.51 / 1.78 | 3.10 / 1.00 | 512 | 28 | 465 / 549 | 27.0 % | 6 | 0 (0.00 %) · 0 | -457 · 0.43 · 20 |
| w|9|105 | шорт | 1.94 / ∞ / 10.20 / 21.09 | 11.08 / 1.94 | 356 | 12 | 158 / 210 | 31.8 % | 6 | 0 (0.00 %) · 0 | 205 · 2.17 · 18 |
| w|9|106 | лонг | 0.95 / ∞ / 6.05 / 4.73 | 3.91 / 0.95 | 635 | 26 | 486 / 504 | 35.1 % | 6 | 0 (0.00 %) · 0 | -459 · 0.53 · 25 |
| w|9|106 | шорт | ∞ / ∞ / 7.35 / 2.73 | 5.04 / 2.73 | 298 | 12 | 166 / 257 | 24.5 % | 6 | 0 (0.00 %) · 0 | 489 · 8.59 · 17 |
| w|9|107 | лонг | 0.95 / ∞ / 6.84 / 1.76 | 3.18 / 0.95 | 479 | 27 | 483 / 590 | 24.2 % | 6 | 0 (0.00 %) · 0 | -88 · 0.83 · 19 |
| w|9|107 | шорт | 1.61 / ∞ / 37.37 / 2.31 | 13.76 / 1.61 | 299 | 12 | 158 / 240 | 27.6 % | 6 | 0 (0.00 %) · 0 | 241 · 2.16 · 21 |
| w|9|108 | лонг | 1.14 / ∞ / 5.84 / 2.73 | 3.23 / 1.14 | 640 | 28 | 465 / 479 | 36.4 % | 6 | 0 (0.00 %) · 0 | -672 · 0.39 · 25 |
| w|9|108 | шорт | ∞ / ∞ / 9.66 / 2.08 | 5.87 / 2.08 | 329 | 12 | 178 / 231 | 28.4 % | 6 | 0 (0.00 %) · 0 | 438 · 15.17 · 17 |
| w|9|109 | лонг | 1.03 / ∞ / 14.19 / 2.17 | 5.80 / 1.03 | 555 | 26 | 483 / 590 | 28.1 % | 6 | 0 (0.00 %) · 0 | -498 · 0.48 · 24 |
| w|9|109 | шорт | 2.61 / ∞ / 16.78 / 11.72 | 10.37 / 2.61 | 396 | 13 | 158 / 210 | 38.8 % | 6 | 0 (0.00 %) · 0 | 430 · 3.45 · 23 |
| w|9|110 | лонг | 1.00 / ∞ / 3.91 / 1.78 | 2.23 / 1.00 | 474 | 28 | 476 / 489 | 26.6 % | 6 | 0 (0.00 %) · 0 | -253 · 0.68 · 23 |
| w|9|110 | шорт | 1.61 / ∞ / 10.07 / 2.22 | 4.63 / 1.61 | 305 | 14 | 158 / 309 | 27.3 % | 6 | 0 (0.00 %) · 0 | 284 · 2.62 · 18 |
| w|9|111 | лонг | 1.02 / ∞ / 4.39 / 2.01 | 2.47 / 1.02 | 516 | 28 | 465 / 549 | 27.2 % | 6 | 0 (0.00 %) · 0 | -411 · 0.57 · 26 |
| w|9|111 | шорт | 2.13 / ∞ / 17.52 / 2.49 | 7.38 / 2.13 | 335 | 13 | 158 / 290 | 26.2 % | 6 | 0 (0.00 %) · 0 | 335 · 2.91 · 20 |
| w|9|112 | лонг | 1.03 / ∞ / 8.71 / 3.11 | 4.28 / 1.03 | 618 | 28 | 482 / 535 | 33.1 % | 6 | 0 (0.00 %) · 0 | -571 · 0.49 · 27 |
| w|9|112 | шорт | ∞ / ∞ / 15.53 / 10.95 | 13.24 / 10.95 | 353 | 12 | 19 / 185 | 33.0 % | 6 | 0 (0.00 %) · 0 | 223 · 2.27 · 17 |
| w|9|113 | лонг | 1.10 / ∞ / 6.57 / 1.92 | 3.20 / 1.10 | 490 | 26 | 378 / 444 | 29.0 % | 6 | 0 (0.00 %) · 0 | -317 · 0.60 · 20 |
| w|9|113 | шорт | 1.61 / ∞ / 19.49 / 2.31 | 7.80 / 1.61 | 288 | 12 | 158 / 210 | 31.4 % | 7 | 0 (0.00 %) · 0 | 352 · 3.44 · 18 |
| w|9|114 | лонг | 1.02 / ∞ / 7.56 / 2.08 | 3.56 / 1.02 | 594 | 28 | 478 / 549 | 31.3 % | 6 | 0 (0.00 %) · 0 | -273 · 0.66 · 23 |
| w|9|114 | шорт | 1.85 / ∞ / 8.60 / 2.28 | 4.24 / 1.85 | 286 | 13 | 158 / 231 | 24.6 % | 6 | 0 (0.00 %) · 0 | 279 · 2.59 · 19 |
| w|9|115 | лонг | 1.01 / ∞ / 5.89 / 1.74 | 2.88 / 1.01 | 447 | 26 | 465 / 549 | 23.6 % | 6 | 0 (0.00 %) · 0 | -535 · 0.44 · 23 |
| w|9|115 | шорт | ∞ / ∞ / 8.30 / 1.86 | 5.08 / 1.86 | 319 | 13 | 159 / 333 | 25.2 % | 6 | 0 (0.00 %) · 0 | 294 · 5.57 · 15 |
| w|9|116 | лонг | 1.19 / ∞ / 5.94 / 4.67 | 3.94 / 1.19 | 572 | 25 | 316 / 389 | 36.2 % | 6 | 0 (0.00 %) · 0 | -175 · 0.74 · 21 |
| w|9|116 | шорт | 2.00 / ∞ / 34.83 / 2.73 | 13.19 / 2.00 | 346 | 13 | 172 / 253 | 28.7 % | 6 | 0 (0.00 %) · 0 | 493 · 8.64 · 19 |
| w|9|117 | лонг | 1.23 / ∞ / 4.72 / 2.00 | 2.65 / 1.23 | 516 | 26 | 386 / 439 | 30.7 % | 6 | 0 (0.00 %) · 0 | -454 · 0.53 · 25 |
| w|9|117 | шорт | 1.96 / ∞ / 11.12 / 2.97 | 5.35 / 1.96 | 339 | 14 | 158 / 210 | 30.2 % | 6 | 0 (0.00 %) · 0 | 301 · 2.44 · 21 |
| w|9|118 | лонг | 1.12 / ∞ / 3.88 / 1.49 | 2.16 / 1.12 | 439 | 26 | 388 / 442 | 26.1 % | 6 | 0 (0.00 %) · 0 | -453 · 0.54 · 25 |
| w|9|118 | шорт | 2.03 / ∞ / 19.35 / 20.60 | 13.99 / 2.03 | 347 | 12 | 158 / 210 | 31.0 % | 6 | 0 (0.00 %) · 0 | 395 · 3.74 · 20 |
| w|9|119 | лонг | 1.10 / ∞ / 16.00 / 1.96 | 6.35 / 1.10 | 575 | 26 | 465 / 549 | 30.3 % | 6 | 0 (0.00 %) · 0 | -431 · 0.54 · 22 |
| w|9|119 | шорт | 1.50 / ∞ / 19.79 / 2.45 | 7.91 / 1.50 | 300 | 14 | 172 / 253 | 27.1 % | 6 | 0 (0.00 %) · 0 | 357 · 3.04 · 19 |
| w|9|120 | лонг | 0.80 / ∞ / 6.68 / 1.51 | 3.00 / 0.80 | 445 | 26 | 465 / 549 | 23.4 % | 6 | 0 (0.00 %) · 0 | -433 · 0.55 · 24 |
| w|9|120 | шорт | 1.84 / ∞ / 14.72 / 1.53 | 6.03 / 1.53 | 259 | 12 | 158 / 333 | 22.2 % | 6 | 0 (0.00 %) · 0 | 546 · 9.47 · 20 |
| w|9|121 | лонг | 1.16 / ∞ / 3.44 / 2.60 | 2.40 / 1.16 | 510 | 26 | 388 / 442 | 30.3 % | 6 | 0 (0.00 %) · 0 | -467 · 0.52 · 24 |
| w|9|121 | шорт | 1.78 / ∞ / 20.68 / 2.22 | 8.23 / 1.78 | 323 | 13 | 172 / 253 | 26.8 % | 6 | 0 (0.00 %) · 0 | 337 · 6.23 · 16 |
| w|9|122 | лонг | 0.93 / ∞ / 4.28 / 2.72 | 2.64 / 0.93 | 515 | 26 | 492 / 545 | 27.2 % | 6 | 0 (0.00 %) · 0 | -563 · 0.42 · 23 |
| w|9|122 | шорт | ∞ / ∞ / 17.12 / 2.18 | 9.65 / 2.18 | 300 | 12 | 148 / 296 | 27.5 % | 6 | 0 (0.00 %) · 0 | 331 · 2.89 · 17 |
| w|9|123 | лонг | 1.07 / ∞ / 5.10 / 3.57 | 3.25 / 1.07 | 586 | 26 | 482 / 535 | 31.3 % | 6 | 0 (0.00 %) · 0 | -128 · 0.80 · 21 |
| w|9|123 | шорт | 1.72 / ∞ / 10.59 / 3.44 | 5.25 / 1.72 | 321 | 13 | 158 / 210 | 28.7 % | 6 | 0 (0.00 %) · 0 | 546 · 18.68 · 18 |
| w|9|124 | лонг | 1.00 / ∞ / 2.84 / 1.97 | 1.94 / 1.00 | 427 | 27 | 494 / 549 | 22.5 % | 6 | 0 (0.00 %) · 0 | -449 · 0.53 · 24 |
| w|9|124 | шорт | 1.61 / ∞ / 19.52 / 9.58 | 10.23 / 1.61 | 337 | 13 | 158 / 210 | 30.1 % | 6 | 0 (0.00 %) · 0 | 224 · 2.07 · 19 |
| w|9|125 | лонг | 0.97 / ∞ / 4.62 / 1.69 | 2.42 / 0.97 | 499 | 26 | 334 / 430 | 30.0 % | 6 | 0 (0.00 %) · 0 | -265 · 0.61 · 21 |
| w|9|125 | шорт | 2.19 / ∞ / 15.49 / 1.91 | 6.53 / 1.91 | 308 | 12 | 158 / 333 | 22.5 % | 6 | 0 (0.00 %) · 0 | 477 · 3.72 · 22 |
| w|9|126 | лонг | 0.96 / ∞ / 5.16 / 2.58 | 2.90 / 0.96 | 537 | 27 | 492 / 545 | 28.4 % | 6 | 0 (0.00 %) · 0 | -575 · 0.48 · 26 |
| w|9|126 | шорт | 1.61 / ∞ / 20.90 / 19.56 | 14.02 / 1.61 | 348 | 12 | 158 / 210 | 31.1 % | 6 | 0 (0.00 %) · 0 | 405 · 3.31 · 20 |
| w|9|127 | лонг | 1.26 / ∞ / 6.88 / 3.11 | 3.75 / 1.26 | 579 | 26 | 373 / 389 | 36.7 % | 6 | 0 (0.00 %) · 0 | -436 · 0.55 · 25 |
| w|9|127 | шорт | ∞ / ∞ / 9.51 / 2.69 | 6.10 / 2.69 | 329 | 13 | 132 / 201 | 32.9 % | 6 | 0 (0.00 %) · 0 | 498 · 15.85 · 17 |
| w|9|128 | лонг | 1.11 / ∞ / 4.72 / 1.69 | 2.50 / 1.11 | 483 | 26 | 306 / 389 | 30.6 % | 6 | 0 (0.00 %) · 0 | -11 · 0.98 · 18 |
| w|9|128 | шорт | 2.50 / ∞ / 10.44 / 2.20 | 5.05 / 2.20 | 357 | 14 | 158 / 290 | 27.9 % | 6 | 0 (0.00 %) · 0 | 201 · 1.96 · 18 |
| w|9|129 | лонг | 1.24 / ∞ / 6.56 / 2.40 | 3.40 / 1.24 | 583 | 27 | 388 / 442 | 34.6 % | 6 | 0 (0.00 %) · 0 | -302 · 0.63 · 23 |
| w|9|129 | шорт | 1.41 / ∞ / 17.21 / 1.91 | 6.84 / 1.41 | 284 | 12 | 158 / 314 | 21.4 % | 6 | 0 (0.00 %) · 0 | 412 · 7.39 · 18 |
| w|9|130 | лонг | 1.08 / ∞ / 9.48 / 2.16 | 4.24 / 1.08 | 621 | 27 | 404 / 470 | 35.7 % | 6 | 0 (0.00 %) · 0 | -605 · 0.46 · 26 |
| w|9|130 | шорт | 1.72 / ∞ / 6.79 / 1.93 | 3.48 / 1.72 | 211 | 12 | 158 / 278 | 16.8 % | 6 | 0 (0.00 %) · 0 | 371 · 3.57 · 17 |
| w|9|131 | лонг | 1.24 / ∞ / 5.74 / 1.25 | 2.74 / 1.24 | 486 | 26 | 316 / 389 | 30.8 % | 6 | 0 (0.00 %) · 0 | -326 · 0.60 · 22 |
| w|9|131 | шорт | 1.72 / ∞ / 11.17 / 2.26 | 5.05 / 1.72 | 318 | 14 | 172 / 272 | 25.6 % | 6 | 0 (0.00 %) · 0 | 554 · 9.60 · 22 |
| w|9|132 | лонг | 1.27 / ∞ / 3.75 / 2.39 | 2.47 / 1.27 | 532 | 26 | 320 / 373 | 34.4 % | 6 | 0 (0.00 %) · 0 | -482 · 0.50 · 24 |
| w|9|132 | шорт | 1.61 / ∞ / 9.18 / 2.84 | 4.54 / 1.61 | 308 | 13 | 158 / 210 | 27.5 % | 6 | 0 (0.00 %) · 0 | 334 · 3.31 · 18 |
| w|9|133 | лонг | 0.92 / ∞ / 4.42 / 3.07 | 2.81 / 0.92 | 572 | 26 | 465 / 499 | 31.8 % | 6 | 0 (0.00 %) · 0 | -603 · 0.46 · 25 |
| w|9|133 | шорт | 1.72 / ∞ / 18.46 / 1.76 | 7.31 / 1.72 | 264 | 13 | 158 / 247 | 26.6 % | 6 | 0 (0.00 %) · 0 | 443 · 7.87 · 20 |
| w|9|134 | лонг | 1.28 / ∞ / 3.17 / 1.81 | 2.09 / 1.28 | 491 | 28 | 322 / 389 | 31.1 % | 6 | 0 (0.00 %) · 0 | -303 · 0.63 · 23 |
| w|9|134 | шорт | 1.84 / ∞ / 10.77 / 1.64 | 4.75 / 1.64 | 285 | 13 | 163 / 278 | 24.7 % | 6 | 0 (0.00 %) · 0 | 523 · 17.92 · 18 |
| w|9|135 | лонг | 0.96 / ∞ / 30.93 / 1.24 | 11.05 / 0.96 | 514 | 26 | 484 / 549 | 27.1 % | 6 | 0 (0.00 %) · 0 | -446 · 0.53 · 23 |
| w|9|135 | шорт | 1.87 / ∞ / 9.19 / 2.44 | 4.50 / 1.87 | 296 | 13 | 158 / 231 | 27.9 % | 6 | 0 (0.00 %) · 0 | 405 · 7.29 · 15 |
| w|9|136 | лонг | 1.07 / ∞ / 4.27 / 1.77 | 2.37 / 1.07 | 455 | 26 | 465 / 549 | 24.0 % | 6 | 0 (0.00 %) · 0 | -331 · 0.60 · 22 |
| w|9|136 | шорт | ∞ / ∞ / 13.79 / 1.95 | 7.87 / 1.95 | 277 | 11 | 148 / 231 | 26.1 % | 6 | 0 (0.00 %) · 0 | 391 · 3.23 · 21 |
| w|9|137 | лонг | 0.99 / ∞ / 4.97 / 2.00 | 2.66 / 0.99 | 431 | 25 | 465 / 465 | 24.9 % | 6 | 0 (0.00 %) · 0 | -427 · 0.55 · 24 |
| w|9|137 | шорт | 20.09 / ∞ / 11.85 / 3.03 | 11.66 / 3.03 | 372 | 13 | 132 / 201 | 41.2 % | 6 | 0 (0.00 %) · 0 | 487 · ∞ · 15 |
| w|9|138 | лонг | 1.13 / ∞ / 10.57 / 1.83 | 4.51 / 1.13 | 576 | 26 | 386 / 439 | 34.3 % | 6 | 0 (0.00 %) · 0 | -579 · 0.40 · 23 |
| w|9|138 | шорт | 1.18 / ∞ / 16.69 / 2.36 | 6.74 / 1.18 | 258 | 12 | 158 / 231 | 24.3 % | 6 | 0 (0.00 %) · 0 | 341 · 3.36 · 20 |
| w|9|139 | лонг | 1.25 / ∞ / 3.09 / 1.41 | 1.92 / 1.25 | 383 | 25 | 386 / 439 | 22.8 % | 6 | 0 (0.00 %) · 0 | -303 · 0.63 · 23 |
| w|9|139 | шорт | 1.84 / ∞ / 9.58 / 3.45 | 4.96 / 1.84 | 336 | 14 | 158 / 210 | 30.0 % | 6 | 0 (0.00 %) · 0 | 519 · 16.46 · 17 |
| w|9|140 | лонг | 0.96 / ∞ / 13.37 / 1.51 | 5.28 / 0.96 | 476 | 26 | 465 / 549 | 25.1 % | 6 | 0 (0.00 %) · 0 | -138 · 0.79 · 20 |
| w|9|140 | шорт | ∞ / ∞ / 71.35 / 2.37 | 36.86 / 2.37 | 336 | 12 | 132 / 240 | 31.1 % | 6 | 0 (0.00 %) · 0 | 450 · 14.41 · 18 |
| w|9|141 | лонг | 0.92 / ∞ / 4.49 / 2.07 | 2.49 / 0.92 | 402 | 25 | 494 / 549 | 21.2 % | 6 | 0 (0.00 %) · 0 | -176 · 0.74 · 21 |
| w|9|141 | шорт | 2.15 / ∞ / 8.51 / 2.39 | 4.35 / 2.15 | 317 | 13 | 172 / 231 | 36.8 % | 6 | 0 (0.00 %) · 0 | 216 · 2.49 · 14 |
| w|9|142 | лонг | 1.14 / ∞ / 7.10 / 2.08 | 3.44 / 1.14 | 591 | 27 | 386 / 439 | 35.2 % | 6 | 0 (0.00 %) · 0 | -181 · 0.74 · 22 |
| w|9|142 | шорт | 1.41 / ∞ / 20.26 / 3.15 | 8.27 / 1.41 | 353 | 14 | 158 / 210 | 31.5 % | 6 | 0 (0.00 %) · 0 | 462 · 14.76 · 16 |
| w|9|143 | лонг | 1.32 / ∞ / 4.70 / 1.63 | 2.55 / 1.32 | 524 | 26 | 322 / 389 | 33.2 % | 6 | 0 (0.00 %) · 0 | -250 · 0.64 · 22 |
| w|9|143 | шорт | 2.26 / ∞ / 11.12 / 19.45 | 10.94 / 2.26 | 383 | 14 | 158 / 210 | 34.2 % | 6 | 0 (0.00 %) · 0 | 409 · 2.96 · 21 |
| w|9|144 | лонг | 0.93 / ∞ / 24.43 / 1.90 | 9.09 / 0.93 | 495 | 26 | 497 / 580 | 25.3 % | 6 | 0 (0.00 %) · 0 | -7 · 0.99 · 20 |
| w|9|144 | шорт | ∞ / ∞ / 10.08 / 12.98 | 11.53 / 10.08 | 340 | 12 | 19 / 119 | 46.0 % | 6 | 0 (0.00 %) · 0 | 373 · 13.07 · 16 |
| w|9|145 | лонг | 1.10 / ∞ / 7.01 / 3.05 | 3.72 / 1.10 | 631 | 28 | 488 / 549 | 33.3 % | 6 | 0 (0.00 %) · 0 | -343 · 0.58 · 21 |
| w|9|145 | шорт | 1.57 / ∞ / 15.57 / 1.85 | 6.33 / 1.57 | 259 | 14 | 172 / 261 | 28.0 % | 6 | 0 (0.00 %) · 0 | 519 · 9.06 · 19 |
| w|9|146 | лонг | 0.79 / ∞ / 3.60 / 1.44 | 1.94 / 0.79 | 384 | 26 | 492 / 545 | 20.3 % | 6 | 0 (0.00 %) · 0 | -343 · 0.59 · 22 |
| w|9|146 | шорт | 1.39 / ∞ / 68.34 / 2.72 | 24.15 / 1.39 | 323 | 13 | 172 / 253 | 26.8 % | 6 | 0 (0.00 %) · 0 | 335 · 6.19 · 16 |
| w|9|147 | лонг | 1.17 / ∞ / 4.28 / 2.05 | 2.50 / 1.17 | 503 | 26 | 312 / 389 | 31.8 % | 6 | 0 (0.00 %) · 0 | -128 · 0.80 · 21 |
| w|9|147 | шорт | 1.96 / ∞ / 12.59 / 24.83 | 13.13 / 1.96 | 379 | 13 | 158 / 210 | 37.1 % | 6 | 0 (0.00 %) · 0 | 364 · 3.08 · 18 |
| w|9|148 | лонг | 1.03 / ∞ / 6.11 / 1.35 | 2.83 / 1.03 | 527 | 28 | 465 / 549 | 27.8 % | 6 | 0 (0.00 %) · 0 | -525 · 0.44 · 22 |
| w|9|148 | шорт | 1.50 / ∞ / 18.62 / 2.42 | 7.51 / 1.50 | 294 | 13 | 172 / 253 | 29.2 % | 6 | 0 (0.00 %) · 0 | 418 · 3.89 · 19 |
| w|9|149 | лонг | 0.91 / ∞ / 5.29 / 1.45 | 2.55 / 0.91 | 470 | 26 | 492 / 545 | 24.9 % | 6 | 0 (0.00 %) · 0 | -406 · 0.58 · 25 |
| w|9|149 | шорт | 1.87 / ∞ / 8.58 / 2.39 | 4.28 / 1.87 | 295 | 13 | 159 / 231 | 25.4 % | 6 | 0 (0.00 %) · 0 | 346 · 2.66 · 22 |
| w|9|150 | лонг | 0.97 / ∞ / 4.95 / 1.78 | 2.57 / 0.97 | 528 | 28 | 476 / 494 | 29.5 % | 6 | 0 (0.00 %) · 0 | -430 · 0.48 · 22 |
| w|9|150 | шорт | 2.07 / ∞ / 10.56 / 21.01 | 11.21 / 2.07 | 362 | 13 | 158 / 210 | 35.5 % | 6 | 0 (0.00 %) · 0 | 410 · 7.37 · 15 |
| w|9|151 | лонг | 0.94 / ∞ / 12.38 / 1.95 | 5.09 / 0.94 | 494 | 26 | 494 / 549 | 26.1 % | 6 | 0 (0.00 %) · 0 | -93 · 0.82 · 20 |
| w|9|151 | шорт | 1.39 / ∞ / 19.32 / 2.42 | 7.71 / 1.39 | 282 | 12 | 172 / 253 | 23.4 % | 6 | 0 (0.00 %) · 0 | 238 · 4.70 · 14 |
| w|9|152 | лонг | 0.93 / ∞ / 6.29 / 1.49 | 2.90 / 0.93 | 441 | 25 | 482 / 549 | 23.3 % | 6 | 0 (0.00 %) · 0 | -378 · 0.61 · 27 |
| w|9|152 | шорт | ∞ / ∞ / 14.73 / 10.83 | 12.78 / 10.83 | 349 | 12 | 19 / 185 | 32.6 % | 6 | 0 (0.00 %) · 0 | 306 · 2.75 · 22 |
| w|9|153 | лонг | 1.06 / ∞ / 7.44 / 1.73 | 3.41 / 1.06 | 509 | 26 | 330 / 421 | 31.0 % | 6 | 0 (0.00 %) · 0 | -487 · 0.49 · 24 |
| w|9|153 | шорт | 2.15 / ∞ / 12.23 / 2.49 | 5.62 / 2.15 | 306 | 13 | 158 / 249 | 30.7 % | 6 | 0 (0.00 %) · 0 | 221 · 2.06 · 20 |
| w|9|154 | лонг | 0.98 / ∞ / 3.97 / 4.81 | 3.25 / 0.98 | 541 | 26 | 483 / 590 | 27.3 % | 6 | 0 (0.00 %) · 0 | -222 · 0.66 · 19 |
| w|9|154 | шорт | 2.26 / ∞ / 10.58 / 12.20 | 8.35 / 2.26 | 362 | 13 | 158 / 210 | 32.4 % | 6 | 0 (0.00 %) · 0 | 308 · 2.76 · 18 |
| w|9|155 | лонг | 1.08 / ∞ / 9.32 / 1.80 | 4.06 / 1.08 | 486 | 25 | 334 / 427 | 29.4 % | 6 | 0 (0.00 %) · 0 | -248 · 0.69 · 23 |
| w|9|155 | шорт | ∞ / ∞ / 19.22 / 2.20 | 10.71 / 2.20 | 346 | 13 | 148 / 296 | 31.7 % | 6 | 0 (0.00 %) · 0 | 448 · 15.49 · 16 |
| w|9|156 | лонг | 1.01 / ∞ / 4.29 / 3.11 | 2.80 / 1.01 | 543 | 26 | 314 / 382 | 34.7 % | 6 | 0 (0.00 %) · 0 | -88 · 0.83 · 19 |
| w|9|156 | шорт | 16.23 / ∞ / 15.88 / 2.39 | 11.50 / 2.39 | 300 | 12 | 132 / 290 | 23.4 % | 6 | 0 (0.00 %) · 0 | 462 · 8.18 · 18 |
| w|9|157 | лонг | 1.18 / ∞ / 7.41 / 1.64 | 3.41 / 1.18 | 492 | 25 | 386 / 439 | 29.3 % | 6 | 0 (0.00 %) · 0 | -539 · 0.45 · 24 |
| w|9|157 | шорт | 1.57 / ∞ / 22.50 / 2.60 | 8.89 / 1.57 | 296 | 12 | 172 / 272 | 28.3 % | 6 | 0 (0.00 %) · 0 | 421 · 3.40 · 22 |
| w|9|158 | лонг | 0.98 / ∞ / 7.56 / 2.01 | 3.52 / 0.98 | 546 | 26 | 386 / 439 | 32.5 % | 6 | 0 (0.00 %) · 0 | -433 · 0.54 · 24 |
| w|9|158 | шорт | 1.18 / ∞ / 8.07 / 2.79 | 4.01 / 1.18 | 274 | 14 | 172 / 253 | 22.7 % | 6 | 0 (0.00 %) · 0 | 397 · 3.75 · 18 |
| w|9|159 | лонг | 0.92 / ∞ / 3.57 / 1.62 | 2.04 / 0.92 | 401 | 27 | 465 / 479 | 22.8 % | 6 | 0 (0.00 %) · 0 | -346 · 0.58 · 21 |
| w|9|159 | шорт | 1.49 / ∞ / 12.79 / 1.96 | 5.41 / 1.49 | 308 | 13 | 158 / 352 | 22.0 % | 6 | 0 (0.00 %) · 0 | 417 · 13.43 · 16 |
| w|9|160 | лонг | 0.92 / ∞ / 7.07 / 1.65 | 3.21 / 0.92 | 497 | 28 | 494 / 549 | 26.2 % | 6 | 0 (0.00 %) · 0 | -530 · 0.45 · 24 |
| w|9|160 | шорт | 1.96 / ∞ / 126.25 / 13.32 | 47.18 / 1.96 | 404 | 13 | 158 / 210 | 36.1 % | 6 | 0 (0.00 %) · 0 | 315 · 5.89 · 14 |
| w|9|161 | лонг | 0.93 / ∞ / 4.14 / 1.28 | 2.12 / 0.93 | 411 | 26 | 504 / 537 | 21.9 % | 6 | 0 (0.00 %) · 0 | -24 · 0.96 · 20 |
| w|9|161 | шорт | ∞ / ∞ / 11.82 / 2.68 | 7.25 / 2.68 | 378 | 13 | 132 / 206 | 34.0 % | 6 | 0 (0.00 %) · 0 | 403 · 14.04 · 17 |
| w|9|162 | лонг | 1.09 / ∞ / 4.55 / 1.42 | 2.35 / 1.09 | 487 | 28 | 484 / 549 | 25.7 % | 6 | 0 (0.00 %) · 0 | -313 · 0.61 · 22 |
| w|9|162 | шорт | 1.84 / ∞ / 7.10 / 22.48 | 10.47 / 1.84 | 339 | 13 | 158 / 210 | 30.3 % | 6 | 0 (0.00 %) · 0 | 419 · 7.50 · 16 |
| w|9|163 | лонг | 0.99 / ∞ / 4.31 / 2.07 | 2.46 / 0.99 | 509 | 27 | 465 / 549 | 26.8 % | 6 | 0 (0.00 %) · 0 | -165 · 0.76 · 21 |
| w|9|163 | шорт | 13.70 / ∞ / 7.35 / 13.17 | 11.41 / 7.35 | 363 | 13 | 49 / 209 | 39.5 % | 6 | 0 (0.00 %) · 0 | 428 · 3.96 · 17 |
| w|9|164 | лонг | 0.87 / ∞ / 2.77 / 2.32 | 1.99 / 0.87 | 434 | 28 | 502 / 529 | 23.4 % | 6 | 0 (0.00 %) · 0 | -616 · 0.43 · 23 |
| w|9|164 | шорт | 1.72 / ∞ / 9.30 / 15.16 | 8.72 / 1.72 | 292 | 11 | 158 / 210 | 26.1 % | 6 | 0 (0.00 %) · 0 | 405 · 7.28 · 18 |
| w|9|165 | лонг | 0.99 / ∞ / 4.84 / 2.06 | 2.63 / 0.99 | 470 | 26 | 465 / 549 | 24.8 % | 6 | 0 (0.00 %) · 0 | -581 · 0.47 · 26 |
| w|9|165 | шорт | ∞ / ∞ / 40.49 / 2.79 | 21.64 / 2.79 | 381 | 13 | 132 / 201 | 38.1 % | 6 | 0 (0.00 %) · 0 | 244 · 2.17 · 21 |
| w|9|166 | лонг | 1.18 / ∞ / 2.96 / 3.14 | 2.43 / 1.18 | 519 | 26 | 386 / 439 | 30.9 % | 6 | 0 (0.00 %) · 0 | -272 · 0.59 · 19 |
| w|9|166 | шорт | 1.90 / ∞ / 18.72 / 2.37 | 7.66 / 1.90 | 309 | 13 | 158 / 272 | 29.6 % | 6 | 0 (0.00 %) · 0 | 512 · 4.55 · 21 |
| w|9|167 | лонг | 0.95 / ∞ / 6.48 / 2.06 | 3.16 / 0.95 | 497 | 26 | 494 / 549 | 26.2 % | 6 | 0 (0.00 %) · 0 | -656 · 0.41 · 26 |
| w|9|167 | шорт | 1.29 / ∞ / 23.20 / 3.13 | 9.20 / 1.29 | 349 | 14 | 158 / 210 | 34.2 % | 6 | 0 (0.00 %) · 0 | 298 · 2.70 · 19 |
| w|9|168 | лонг | 1.09 / ∞ / 6.81 / 1.89 | 3.27 / 1.09 | 528 | 27 | 465 / 469 | 30.4 % | 6 | 0 (0.00 %) · 0 | -120 · 0.82 · 23 |
| w|9|168 | шорт | 20.83 / ∞ / 9.38 / 19.53 | 16.58 / 9.38 | 363 | 13 | 19 / 185 | 33.9 % | 6 | 0 (0.00 %) · 0 | 220 · 2.05 · 20 |
| w|9|169 | лонг | 1.03 / ∞ / 17.90 / 1.60 | 6.85 / 1.03 | 554 | 27 | 465 / 549 | 29.2 % | 6 | 0 (0.00 %) · 0 | -326 · 0.60 · 21 |
| w|9|169 | шорт | 1.72 / ∞ / 9.58 / 2.28 | 4.53 / 1.72 | 303 | 14 | 158 / 225 | 28.9 % | 6 | 0 (0.00 %) · 0 | 447 · 7.94 · 20 |
| w|9|170 | лонг | 1.03 / ∞ / 15.25 / 1.78 | 6.02 / 1.03 | 570 | 28 | 484 / 549 | 30.1 % | 6 | 0 (0.00 %) · 0 | -292 · 0.63 · 22 |
| w|9|170 | шорт | 1.39 / ∞ / 25.74 / 12.72 | 13.29 / 1.39 | 354 | 13 | 172 / 253 | 32.0 % | 6 | 0 (0.00 %) · 0 | 234 · 2.12 · 17 |
| w|9|171 | лонг | 1.21 / ∞ / 9.75 / 2.32 | 4.43 / 1.21 | 560 | 26 | 322 / 389 | 35.5 % | 6 | 0 (0.00 %) · 0 | -129 · 0.76 · 18 |
| w|9|171 | шорт | ∞ / ∞ / 17.83 / 1.95 | 9.89 / 1.95 | 326 | 12 | 169 / 352 | 23.2 % | 6 | 0 (0.00 %) · 0 | 382 · 3.15 · 22 |
| w|9|172 | лонг | 0.87 / ∞ / 6.38 / 2.55 | 3.27 / 0.87 | 573 | 26 | 500 / 566 | 29.6 % | 6 | 0 (0.00 %) · 0 | -465 · 0.51 · 23 |
| w|9|172 | шорт | 1.94 / ∞ / 9.55 / 2.71 | 4.73 / 1.94 | 335 | 14 | 158 / 290 | 26.1 % | 6 | 0 (0.00 %) · 0 | 387 · 13.52 · 16 |
| w|9|173 | лонг | 1.16 / ∞ / 7.87 / 1.75 | 3.60 / 1.16 | 591 | 28 | 310 / 419 | 36.1 % | 6 | 0 (0.00 %) · 0 | -421 · 0.56 · 25 |
| w|9|173 | шорт | ∞ / ∞ / 11.19 / 9.99 | 10.59 / 9.99 | 310 | 11 | 46 / 185 | 29.0 % | 6 | 0 (0.00 %) · 0 | 351 · 12.37 · 14 |
| w|9|174 | лонг | 0.96 / ∞ / 3.72 / 1.87 | 2.18 / 0.96 | 420 | 27 | 465 / 549 | 22.1 % | 6 | 0 (0.00 %) · 0 | -327 · 0.61 · 23 |
| w|9|174 | шорт | ∞ / ∞ / 7.29 / 18.81 | 13.05 / 7.29 | 299 | 10 | 46 / 209 | 32.6 % | 6 | 0 (0.00 %) · 0 | 243 · 2.39 · 16 |
| w|9|175 | лонг | 0.92 / ∞ / 4.06 / 1.65 | 2.21 / 0.92 | 452 | 28 | 465 / 549 | 23.8 % | 6 | 0 (0.00 %) · 0 | -409 · 0.50 · 21 |
| w|9|175 | шорт | ∞ / ∞ / 56.54 / 20.64 | 38.59 / 20.64 | 445 | 13 | 12 / 185 | 41.6 % | 6 | 0 (0.00 %) · 0 | 303 · 5.70 · 17 |
| w|9|176 | лонг | 0.95 / ∞ / 8.83 / 1.41 | 3.73 / 0.95 | 488 | 28 | 486 / 504 | 27.0 % | 6 | 0 (0.00 %) · 0 | -545 · 0.43 · 24 |
| w|9|176 | шорт | 1.72 / ∞ / 38.65 / 2.23 | 14.20 / 1.72 | 332 | 13 | 172 / 253 | 30.0 % | 6 | 0 (0.00 %) · 0 | 366 · 2.75 · 21 |
| w|9|177 | лонг | 1.07 / ∞ / 14.47 / 1.27 | 5.60 / 1.07 | 475 | 25 | 320 / 373 | 30.7 % | 6 | 0 (0.00 %) · 0 | -386 · 0.51 · 21 |
| w|9|177 | шорт | 1.84 / ∞ / 24.93 / 2.24 | 9.67 / 1.84 | 272 | 12 | 158 / 243 | 22.9 % | 6 | 0 (0.00 %) · 0 | 503 · 15.99 · 17 |
| w|9|178 | лонг | 0.97 / ∞ / 7.20 / 1.30 | 3.16 / 0.97 | 521 | 29 | 512 / 587 | 26.4 % | 6 | 0 (0.00 %) · 0 | -457 · 0.43 · 20 |
| w|9|178 | шорт | ∞ / ∞ / 8.66 / 11.73 | 10.19 / 8.66 | 361 | 13 | 19 / 209 | 32.3 % | 6 | 0 (0.00 %) · 0 | 506 · 17.39 · 17 |
| w|9|179 | лонг | 1.26 / ∞ / 17.92 / 2.28 | 7.15 / 1.26 | 569 | 25 | 388 / 442 | 33.8 % | 6 | 0 (0.00 %) · 0 | -302 · 0.63 · 24 |
| w|9|179 | шорт | 1.78 / ∞ / 7.91 / 2.43 | 4.04 / 1.78 | 277 | 13 | 172 / 328 | 20.5 % | 6 | 0 (0.00 %) · 0 | 327 · 2.86 · 20 |
| w|9|180 | лонг | 1.06 / ∞ / 4.52 / 3.15 | 2.91 / 1.06 | 514 | 25 | 465 / 469 | 29.6 % | 6 | 0 (0.00 %) · 0 | -218 · 0.67 · 20 |
| w|9|180 | шорт | 2.18 / ∞ / 15.87 / 2.60 | 6.88 / 2.18 | 335 | 13 | 158 / 225 | 35.2 % | 6 | 0 (0.00 %) · 0 | 341 · 6.29 · 16 |
| w|9|181 | лонг | 0.97 / ∞ / 12.75 / 1.87 | 5.20 / 0.97 | 536 | 27 | 494 / 549 | 28.3 % | 6 | 0 (0.00 %) · 0 | -615 · 0.44 · 25 |
| w|9|181 | шорт | 1.61 / ∞ / 8.17 / 17.29 | 9.03 / 1.61 | 293 | 12 | 158 / 210 | 26.2 % | 6 | 0 (0.00 %) · 0 | 475 · ∞ · 17 |
| w|9|182 | лонг | 1.22 / ∞ / 44.56 / 2.31 | 16.03 / 1.22 | 663 | 26 | 386 / 439 | 39.5 % | 6 | 0 (0.00 %) · 0 | -421 · 0.57 · 25 |
| w|9|182 | шорт | 1.96 / ∞ / 12.58 / 22.58 | 12.37 / 1.96 | 413 | 14 | 158 / 210 | 36.9 % | 6 | 0 (0.00 %) · 0 | 243 · 2.39 · 17 |
| w|9|183 | лонг | 0.93 / ∞ / 7.04 / 1.88 | 3.28 / 0.93 | 492 | 26 | 465 / 549 | 25.9 % | 6 | 0 (0.00 %) · 0 | -316 · 0.62 · 23 |
| w|9|183 | шорт | 1.57 / ∞ / 10.29 / 2.66 | 4.84 / 1.57 | 305 | 14 | 172 / 253 | 25.3 % | 6 | 0 (0.00 %) · 0 | 479 · 8.44 · 19 |
| w|9|184 | лонг | 1.09 / ∞ / 27.61 / 2.14 | 10.28 / 1.09 | 595 | 26 | 465 / 549 | 31.3 % | 6 | 0 (0.00 %) · 0 | -287 · 0.65 · 24 |
| w|9|184 | шорт | 1.84 / ∞ / 21.57 / 2.38 | 8.60 / 1.84 | 325 | 13 | 158 / 240 | 30.1 % | 6 | 0 (0.00 %) · 0 | 217 · 2.04 · 21 |
| w|9|185 | лонг | 1.09 / ∞ / 5.69 / 3.05 | 3.28 / 1.09 | 512 | 26 | 312 / 389 | 32.5 % | 6 | 0 (0.00 %) · 0 | -341 · 0.59 · 23 |
| w|9|185 | шорт | ∞ / ∞ / 10.77 / 2.54 | 6.66 / 2.54 | 356 | 12 | 163 / 328 | 26.3 % | 6 | 0 (0.00 %) · 0 | 252 · 2.44 · 16 |
| w|9|186 | лонг | 1.27 / ∞ / 4.03 / 2.33 | 2.54 / 1.27 | 512 | 27 | 312 / 419 | 31.3 % | 6 | 0 (0.00 %) · 0 | -326 · 0.59 · 21 |
| w|9|186 | шорт | ∞ / ∞ / 11.84 / 2.54 | 7.19 / 2.54 | 335 | 13 | 132 / 209 | 36.5 % | 6 | 0 (0.00 %) · 0 | 317 · 2.52 · 21 |
| w|9|187 | лонг | 0.93 / ∞ / 6.57 / 1.65 | 3.05 / 0.93 | 488 | 25 | 483 / 510 | 26.8 % | 6 | 0 (0.00 %) · 0 | -616 · 0.45 · 25 |
| w|9|187 | шорт | 1.61 / ∞ / 32.59 / 2.46 | 12.22 / 1.61 | 348 | 14 | 158 / 210 | 37.8 % | 6 | 0 (0.00 %) · 0 | 502 · 15.98 · 20 |
| w|9|188 | лонг | 1.34 / ∞ / 7.54 / 1.73 | 3.54 / 1.34 | 566 | 27 | 320 / 373 | 36.6 % | 6 | 0 (0.00 %) · 0 | -391 · 0.52 · 23 |
| w|9|188 | шорт | 1.52 / ∞ / 24.20 / 3.22 | 9.65 / 1.52 | 348 | 13 | 158 / 210 | 34.1 % | 6 | 0 (0.00 %) · 0 | 357 · 3.47 · 19 |
| w|9|189 | лонг | 1.00 / ∞ / 4.57 / 2.31 | 2.63 / 1.00 | 493 | 26 | 465 / 479 | 28.0 % | 6 | 0 (0.00 %) · 0 | -348 · 0.58 · 22 |
| w|9|189 | шорт | ∞ / ∞ / 11.16 / 1.97 | 6.56 / 1.97 | 310 | 12 | 132 / 328 | 22.9 % | 6 | 0 (0.00 %) · 0 | 235 · 2.34 · 19 |
| w|9|190 | лонг | 1.00 / ∞ / 6.11 / 3.26 | 3.46 / 1.00 | 555 | 27 | 482 / 535 | 29.7 % | 6 | 0 (0.00 %) · 0 | -143 · 0.78 · 20 |
| w|9|190 | шорт | 1.76 / ∞ / 13.15 / 2.01 | 5.64 / 1.76 | 251 | 12 | 158 / 328 | 18.5 % | 6 | 0 (0.00 %) · 0 | 404 · 7.27 · 17 |
| w|9|191 | лонг | 1.18 / ∞ / 5.10 / 2.13 | 2.80 / 1.18 | 583 | 26 | 370 / 419 | 35.6 % | 6 | 0 (0.00 %) · 0 | -96 · 0.81 · 17 |
| w|9|191 | шорт | 2.02 / ∞ / 8.43 / 10.81 | 7.09 / 2.02 | 300 | 11 | 158 / 210 | 26.8 % | 6 | 0 (0.00 %) · 0 | 474 · 16.35 · 17 |
| w|9|192 | лонг | 0.97 / ∞ / 3.96 / 1.36 | 2.10 / 0.97 | 424 | 27 | 484 / 549 | 22.4 % | 6 | 0 (0.00 %) · 0 | -316 · 0.60 · 21 |
| w|9|192 | шорт | 1.29 / ∞ / 22.95 / 1.86 | 8.70 / 1.29 | 332 | 13 | 172 / 253 | 27.5 % | 6 | 0 (0.00 %) · 0 | 380 · 3.14 · 20 |
| w|9|193 | лонг | 1.12 / ∞ / 4.46 / 2.90 | 2.83 / 1.12 | 565 | 27 | 370 / 386 | 35.9 % | 6 | 0 (0.00 %) · 0 | -337 · 0.60 · 24 |
| w|9|193 | шорт | 1.40 / ∞ / 8.91 / 2.82 | 4.38 / 1.40 | 293 | 13 | 172 / 253 | 29.2 % | 6 | 0 (0.00 %) · 0 | 430 · ∞ · 14 |
| w|9|194 | лонг | 0.92 / ∞ / 7.48 / 1.58 | 3.33 / 0.92 | 501 | 26 | 357 / 425 | 30.3 % | 6 | 0 (0.00 %) · 0 | -409 · 0.56 · 23 |
| w|9|194 | шорт | 1.52 / ∞ / ∞ / 2.44 | 1.98 / 1.52 | 288 | 12 | 158 / 290 | 22.5 % | 6 | 0 (0.00 %) · 0 | 346 · 6.37 · 16 |
| w|9|195 | лонг | 0.92 / ∞ / 4.62 / 2.49 | 2.68 / 0.92 | 477 | 26 | 502 / 590 | 24.1 % | 6 | 0 (0.00 %) · 0 | -445 · 0.46 · 21 |
| w|9|195 | шорт | 1.94 / ∞ / 8.27 / 20.04 | 10.08 / 1.94 | 329 | 12 | 158 / 210 | 29.4 % | 6 | 0 (0.00 %) · 0 | 365 · 12.81 · 15 |
| w|9|196 | лонг | 0.91 / ∞ / 6.86 / 4.12 | 3.96 / 0.91 | 594 | 26 | 482 / 535 | 31.8 % | 6 | 0 (0.00 %) · 0 | -587 · 0.47 · 26 |
| w|9|196 | шорт | 2.07 / ∞ / 10.18 / 2.35 | 4.87 / 2.07 | 309 | 14 | 158 / 231 | 26.6 % | 6 | 0 (0.00 %) · 0 | 332 · 2.89 · 19 |
| w|9|197 | лонг | 0.89 / ∞ / 14.12 / 1.42 | 5.48 / 0.89 | 486 | 26 | 492 / 545 | 25.7 % | 6 | 0 (0.00 %) · 0 | -470 · 0.52 · 24 |
| w|9|197 | шорт | 1.84 / ∞ / 88.15 / 15.91 | 35.30 / 1.84 | 291 | 12 | 158 / 210 | 28.6 % | 6 | 0 (0.00 %) · 0 | 160 · 1.92 · 15 |
| w|9|198 | лонг | 1.01 / ∞ / 3.79 / 1.75 | 2.18 / 1.01 | 442 | 27 | 494 / 549 | 23.3 % | 6 | 0 (0.00 %) · 0 | -54 · 0.90 · 18 |
| w|9|198 | шорт | 2.29 / ∞ / 20.57 / 1.64 | 8.17 / 1.64 | 311 | 12 | 158 / 328 | 22.9 % | 6 | 0 (0.00 %) · 0 | 269 · 2.29 · 20 |
| w|9|199 | лонг | 1.30 / ∞ / 2.97 / 1.56 | 1.94 / 1.30 | 471 | 28 | 388 / 442 | 28.0 % | 6 | 0 (0.00 %) · 0 | -538 · 0.51 · 26 |
| w|9|199 | шорт | 1.61 / ∞ / 19.19 / 2.27 | 7.69 / 1.61 | 305 | 13 | 158 / 231 | 26.3 % | 6 | 0 (0.00 %) · 0 | 550 · 9.53 · 18 |
| w|9|999 | лонг | 0.97 / ∞ / 3.88 / 1.60 | 2.15 / 0.97 | 491 | 30 | 494 / 549 | 25.9 % | 6 | 0 (0.00 %) · 0 | -205 · 0.70 · 22 |
| w|9|999 | шорт | 2.48 / ∞ / 12.84 / 3.73 | 6.35 / 2.48 | 464 | 18 | 158 / 210 | 41.5 % | 6 | 0 (0.00 %) · 0 | 532 · 3.55 · 28 |

## Стопы и плечо от ATR

| ряд | ТФ | сделок IS | стоп, % цены: p10 / p50 / p90 | плечо от ATR cap 10: медиана · гистограмма | cap 15: медиана · гистограмма | D(L) при mmr 1 %: 5× / 10× / 15× |
|---|---|---:|---|---|---|---|
| K1c | 2h | 975 | 6.3 / 9.5 / 16.0 | 8 · 3:25 4:47 5:86 6:123 7:144 8:170 9:118 10:262 | 8 · 3:25 4:47 5:86 6:123 7:144 8:170 9:118 10:106 11:51 12:43 13:19 14:13 15:30 | 18.2 / 8.6 / 5.4 % |
| N1c | 2h | 537 | 8.9 / 11.5 / 18.3 | 7 · 3:25 4:47 5:86 6:102 7:123 8:101 9:36 10:17 | 7 · 3:25 4:47 5:86 6:102 7:123 8:101 9:36 10:17 | 18.2 / 8.6 / 5.4 % |
| N1bc | 2h | 537 | 8.9 / 11.5 / 18.3 | 7 · 3:25 4:47 5:86 6:102 7:123 8:101 9:36 10:17 | 7 · 3:25 4:47 5:86 6:102 7:123 8:101 9:36 10:17 | 18.2 / 8.6 / 5.4 % |
| op_K1 | 2h | 975 | 6.3 / 9.5 / 16.0 | 8 · 3:25 4:47 5:86 6:123 7:144 8:170 9:118 10:262 | 8 · 3:25 4:47 5:86 6:123 7:144 8:170 9:118 10:106 11:51 12:43 13:19 14:13 15:30 | 18.2 / 8.6 / 5.4 % |
| op_N1 | 2h | 537 | 8.9 / 11.5 / 18.3 | 7 · 3:25 4:47 5:86 6:102 7:123 8:101 9:36 10:17 | 7 · 3:25 4:47 5:86 6:102 7:123 8:101 9:36 10:17 | 18.2 / 8.6 / 5.4 % |
| op_N1b | 2h | 571 | 8.9 / 11.5 / 18.2 | 6 · 3:64 4:46 5:85 6:101 7:123 8:100 9:35 10:17 | 6 · 3:64 4:46 5:85 6:101 7:123 8:100 9:35 10:17 | 18.2 / 8.6 / 5.4 % |
| w999 | 2h | 738 | 6.4 / 9.8 / 16.7 | 8 · 3:23 4:42 5:73 6:100 7:112 8:127 9:82 10:179 | 8 · 3:23 4:42 5:73 6:100 7:112 8:127 9:82 10:77 11:32 12:24 13:16 14:9 15:21 | 18.2 / 8.6 / 5.4 % |
| w1999 | 2h | 607 | 6.7 / 10.1 / 16.9 | 7 · 3:21 4:38 5:65 6:86 7:94 8:103 9:62 10:138 | 7 · 3:21 4:38 5:65 6:86 7:94 8:103 9:62 10:63 11:25 12:19 13:14 14:4 15:13 | 18.2 / 8.6 / 5.4 % |
| w2999 | 2h | 491 | 6.9 / 10.3 / 17.3 | 7 · 3:21 4:33 5:56 6:71 7:73 8:89 9:48 10:100 | 7 · 3:21 4:33 5:56 6:71 7:73 8:89 9:48 10:49 11:17 12:16 13:9 14:2 15:7 | 18.2 / 8.6 / 5.4 % |
| w3999 | 2h | 333 | 7.1 / 10.9 / 18.0 | 7 · 3:15 4:27 5:45 6:53 7:50 8:60 9:27 10:56 | 7 · 3:15 4:27 5:45 6:53 7:50 8:60 9:27 10:25 11:14 12:8 13:3 14:2 15:4 | 18.2 / 8.6 / 5.4 % |
| w4999 | 2h | 225 | 7.3 / 11.4 / 19.2 | 7 · 3:12 4:19 5:37 6:35 7:33 8:42 9:15 10:32 | 7 · 3:12 4:19 5:37 6:35 7:33 8:42 9:15 10:13 11:10 12:5 13:3 15:1 | 18.2 / 8.6 / 5.4 % |
| w5999 | 2h | 394 | 9.2 / 12.1 / 19.9 | 6 · 3:27 4:42 5:73 6:77 7:92 8:61 9:17 10:5 | 6 · 3:27 4:42 5:73 6:77 7:92 8:61 9:17 10:5 | 18.2 / 8.6 / 5.4 % |
| w6000 | 2h | 194 | 10.1 / 13.0 / 20.9 | 6 · 3:16 4:25 5:41 6:39 7:50 8:21 9:2 | 6 · 3:16 4:25 5:41 6:39 7:50 8:21 9:2 | 18.2 / 8.6 / 5.4 % |
| w6001 | 2h | 196 | 9.8 / 13.0 / 21.1 | 6 · 3:16 4:27 5:41 6:42 7:40 8:25 9:5 | 6 · 3:16 4:27 5:41 6:42 7:40 8:25 9:5 | 18.2 / 8.6 / 5.4 % |
| w6002 | 2h | 187 | 9.9 / 12.7 / 20.7 | 6 · 3:12 4:20 5:42 6:39 7:48 8:21 9:5 | 6 · 3:12 4:20 5:42 6:39 7:48 8:21 9:5 | 18.2 / 8.6 / 5.4 % |
| w6003 | 2h | 189 | 10.0 / 13.1 / 21.2 | 6 · 3:16 4:21 5:41 6:44 7:44 8:22 9:1 | 6 · 3:16 4:21 5:41 6:44 7:44 8:22 9:1 | 18.2 / 8.6 / 5.4 % |
| w6004 | 2h | 185 | 9.9 / 13.4 / 21.1 | 6 · 3:15 4:31 5:38 6:39 7:38 8:20 9:4 | 6 · 3:15 4:31 5:38 6:39 7:38 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6005 | 2h | 193 | 10.0 / 13.2 / 21.0 | 6 · 3:13 4:24 5:41 6:46 7:46 8:20 9:3 | 6 · 3:13 4:24 5:41 6:46 7:46 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w6006 | 2h | 195 | 9.9 / 13.4 / 20.8 | 6 · 3:14 4:25 5:45 6:44 7:44 8:19 9:4 | 6 · 3:14 4:25 5:45 6:44 7:44 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w6007 | 2h | 187 | 10.0 / 13.3 / 21.3 | 6 · 3:16 4:28 5:38 6:40 7:43 8:21 9:1 | 6 · 3:16 4:28 5:38 6:40 7:43 8:21 9:1 | 18.2 / 8.6 / 5.4 % |
| w6008 | 2h | 186 | 10.0 / 12.9 / 21.3 | 6 · 3:16 4:22 5:36 6:40 7:47 8:21 9:4 | 6 · 3:16 4:22 5:36 6:40 7:47 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w6009 | 2h | 187 | 10.0 / 12.8 / 20.7 | 6 · 3:14 4:23 5:41 6:37 7:48 8:22 9:2 | 6 · 3:14 4:23 5:41 6:37 7:48 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w6010 | 2h | 195 | 10.1 / 13.2 / 21.1 | 6 · 3:13 4:26 5:45 6:43 7:46 8:19 9:3 | 6 · 3:13 4:26 5:45 6:43 7:46 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w6011 | 2h | 194 | 10.1 / 13.0 / 21.0 | 6 · 3:13 4:28 5:39 6:44 7:48 8:19 9:3 | 6 · 3:13 4:28 5:39 6:44 7:48 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w6012 | 2h | 189 | 9.9 / 13.3 / 21.5 | 6 · 3:16 4:26 5:42 6:37 7:44 8:21 9:3 | 6 · 3:16 4:26 5:42 6:37 7:44 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w6013 | 2h | 190 | 9.9 / 13.4 / 21.1 | 6 · 3:15 4:25 5:42 6:40 7:44 8:19 9:5 | 6 · 3:15 4:25 5:42 6:40 7:44 8:19 9:5 | 18.2 / 8.6 / 5.4 % |
| w6014 | 2h | 194 | 10.1 / 13.0 / 20.9 | 6 · 3:14 4:25 5:41 6:42 7:50 8:19 9:3 | 6 · 3:14 4:25 5:41 6:42 7:50 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w6015 | 2h | 187 | 10.0 / 13.4 / 21.1 | 6 · 3:13 4:22 5:46 6:38 7:45 8:20 9:3 | 6 · 3:13 4:22 5:46 6:38 7:45 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w6016 | 2h | 189 | 10.0 / 13.4 / 21.1 | 6 · 3:16 4:23 5:42 6:44 7:43 8:18 9:3 | 6 · 3:16 4:23 5:42 6:44 7:43 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w6017 | 2h | 195 | 9.8 / 12.9 / 21.1 | 6 · 3:14 4:28 5:38 6:40 7:48 8:25 9:2 | 6 · 3:14 4:28 5:38 6:40 7:48 8:25 9:2 | 18.2 / 8.6 / 5.4 % |
| w6018 | 2h | 189 | 9.9 / 13.0 / 21.3 | 6 · 3:16 4:24 5:39 6:42 7:41 8:24 9:3 | 6 · 3:16 4:24 5:39 6:42 7:41 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6019 | 2h | 178 | 9.9 / 13.2 / 21.1 | 6 · 3:14 4:21 5:42 6:38 7:39 8:19 9:5 | 6 · 3:14 4:21 5:42 6:38 7:39 8:19 9:5 | 18.2 / 8.6 / 5.4 % |
| w6020 | 2h | 195 | 10.1 / 13.4 / 20.9 | 6 · 3:14 4:26 5:44 6:42 7:46 8:18 9:5 | 6 · 3:14 4:26 5:44 6:42 7:46 8:18 9:5 | 18.2 / 8.6 / 5.4 % |
| w6021 | 2h | 186 | 9.9 / 13.0 / 20.7 | 6 · 3:11 4:23 5:45 6:37 7:46 8:21 9:3 | 6 · 3:11 4:23 5:45 6:37 7:46 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w6022 | 2h | 201 | 9.9 / 13.2 / 21.0 | 6 · 3:15 4:28 5:43 6:44 7:44 8:24 9:3 | 6 · 3:15 4:28 5:43 6:44 7:44 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6023 | 2h | 190 | 9.9 / 12.9 / 20.9 | 6 · 3:13 4:23 5:38 6:43 7:46 8:23 9:4 | 6 · 3:13 4:23 5:38 6:43 7:46 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6024 | 2h | 192 | 10.0 / 12.7 / 21.1 | 6 · 3:17 4:23 5:43 6:36 7:46 8:23 9:4 | 6 · 3:17 4:23 5:43 6:36 7:46 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6025 | 2h | 188 | 10.0 / 12.5 / 19.3 | 6 · 3:11 4:21 5:45 6:36 7:49 8:22 9:4 | 6 · 3:11 4:21 5:45 6:36 7:49 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w6026 | 2h | 201 | 10.0 / 12.9 / 20.4 | 6 · 3:11 4:29 5:43 6:45 7:49 8:22 9:2 | 6 · 3:11 4:29 5:43 6:45 7:49 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w6027 | 2h | 190 | 9.7 / 12.8 / 21.1 | 6 · 3:15 4:22 5:38 6:41 7:46 8:24 9:4 | 6 · 3:15 4:22 5:38 6:41 7:46 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w6028 | 2h | 197 | 9.9 / 13.1 / 21.5 | 6 · 3:17 4:26 5:41 6:40 7:43 8:26 9:4 | 6 · 3:17 4:26 5:41 6:40 7:43 8:26 9:4 | 18.2 / 8.6 / 5.4 % |
| w6029 | 2h | 184 | 10.0 / 13.6 / 21.7 | 6 · 3:17 4:24 5:40 6:37 7:41 8:23 9:2 | 6 · 3:17 4:24 5:40 6:37 7:41 8:23 9:2 | 18.2 / 8.6 / 5.4 % |
| w6030 | 2h | 190 | 9.9 / 12.9 / 19.9 | 6 · 3:11 4:21 5:43 6:44 7:45 8:23 9:3 | 6 · 3:11 4:21 5:43 6:44 7:45 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6031 | 2h | 186 | 10.1 / 13.3 / 21.3 | 6 · 3:15 4:23 5:43 6:39 7:43 8:20 9:3 | 6 · 3:15 4:23 5:43 6:39 7:43 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w6032 | 2h | 190 | 9.8 / 12.7 / 19.5 | 6 · 3:14 4:22 5:39 6:43 7:43 8:26 9:3 | 6 · 3:14 4:22 5:39 6:43 7:43 8:26 9:3 | 18.2 / 8.6 / 5.4 % |
| w6033 | 2h | 196 | 9.9 / 13.0 / 20.5 | 6 · 3:13 4:26 5:45 6:42 7:44 8:22 9:4 | 6 · 3:13 4:26 5:45 6:42 7:44 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w6034 | 2h | 182 | 9.9 / 12.4 / 21.1 | 6 · 3:13 4:19 5:35 6:43 7:49 8:18 9:5 | 6 · 3:13 4:19 5:35 6:43 7:49 8:18 9:5 | 18.2 / 8.6 / 5.4 % |
| w6035 | 2h | 196 | 10.1 / 13.0 / 21.1 | 6 · 3:16 4:27 5:41 6:42 7:47 8:19 9:4 | 6 · 3:16 4:27 5:41 6:42 7:47 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w6036 | 2h | 191 | 10.0 / 13.0 / 20.4 | 6 · 3:15 4:21 5:40 6:45 7:43 8:23 9:4 | 6 · 3:15 4:21 5:40 6:45 7:43 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6037 | 2h | 185 | 9.9 / 13.0 / 21.1 | 6 · 3:15 4:22 5:38 6:37 7:46 8:23 9:4 | 6 · 3:15 4:22 5:38 6:37 7:46 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6038 | 2h | 199 | 9.9 / 12.9 / 21.5 | 6 · 3:16 4:27 5:42 6:40 7:49 8:22 9:3 | 6 · 3:16 4:27 5:42 6:40 7:49 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w6039 | 2h | 193 | 10.1 / 12.9 / 20.9 | 6 · 3:14 4:23 5:38 6:46 7:50 8:20 9:2 | 6 · 3:14 4:23 5:38 6:46 7:50 8:20 9:2 | 18.2 / 8.6 / 5.4 % |
| w6040 | 2h | 203 | 9.9 / 13.3 / 20.8 | 6 · 3:12 4:28 5:48 6:42 7:45 8:24 9:4 | 6 · 3:12 4:28 5:48 6:42 7:45 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w6041 | 2h | 198 | 10.1 / 13.4 / 20.9 | 6 · 3:15 4:27 5:44 6:45 7:46 8:18 9:3 | 6 · 3:15 4:27 5:44 6:45 7:46 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w6042 | 2h | 188 | 10.0 / 12.7 / 19.5 | 6 · 3:12 4:21 5:42 6:40 7:47 8:23 9:3 | 6 · 3:12 4:21 5:42 6:40 7:47 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6043 | 2h | 188 | 10.1 / 13.2 / 21.1 | 6 · 3:15 4:24 5:38 6:47 7:42 8:18 9:4 | 6 · 3:15 4:24 5:38 6:47 7:42 8:18 9:4 | 18.2 / 8.6 / 5.4 % |
| w6044 | 2h | 194 | 10.1 / 13.5 / 20.9 | 6 · 3:15 4:25 5:45 6:45 7:43 8:18 9:3 | 6 · 3:15 4:25 5:45 6:45 7:43 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w6045 | 2h | 200 | 9.9 / 12.8 / 21.1 | 6 · 3:14 4:26 5:39 6:45 7:44 8:27 9:5 | 6 · 3:14 4:26 5:39 6:45 7:44 8:27 9:5 | 18.2 / 8.6 / 5.4 % |
| w6046 | 2h | 193 | 9.9 / 13.3 / 21.1 | 6 · 3:15 4:27 5:40 6:42 7:41 8:23 9:5 | 6 · 3:15 4:27 5:40 6:42 7:41 8:23 9:5 | 18.2 / 8.6 / 5.4 % |
| w6047 | 2h | 191 | 9.9 / 13.2 / 21.1 | 6 · 3:14 4:27 5:43 6:35 7:45 8:24 9:3 | 6 · 3:14 4:27 5:43 6:35 7:45 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6048 | 2h | 191 | 10.0 / 13.4 / 21.1 | 6 · 3:16 4:29 5:38 6:41 7:46 8:20 9:1 | 6 · 3:16 4:29 5:38 6:41 7:46 8:20 9:1 | 18.2 / 8.6 / 5.4 % |
| w6049 | 2h | 187 | 10.1 / 12.7 / 21.3 | 6 · 3:15 4:25 5:32 6:47 7:47 8:17 9:4 | 6 · 3:15 4:25 5:32 6:47 7:47 8:17 9:4 | 18.2 / 8.6 / 5.4 % |
| w6050 | 2h | 196 | 10.0 / 12.9 / 20.9 | 6 · 3:14 4:23 5:42 6:43 7:49 8:21 9:4 | 6 · 3:14 4:23 5:42 6:43 7:49 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w6051 | 2h | 187 | 9.9 / 12.9 / 21.1 | 6 · 3:15 4:22 5:39 6:41 7:43 8:24 9:3 | 6 · 3:15 4:22 5:39 6:41 7:43 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6052 | 2h | 203 | 10.0 / 13.2 / 21.1 | 6 · 3:17 4:27 5:42 6:44 7:46 8:24 9:3 | 6 · 3:17 4:27 5:42 6:44 7:46 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6053 | 2h | 196 | 9.9 / 13.0 / 21.1 | 6 · 3:16 4:25 5:42 6:44 7:41 8:25 9:3 | 6 · 3:16 4:25 5:42 6:44 7:41 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w6054 | 2h | 205 | 10.0 / 13.2 / 21.0 | 6 · 3:17 4:28 5:44 6:44 7:45 8:22 9:5 | 6 · 3:17 4:28 5:44 6:44 7:45 8:22 9:5 | 18.2 / 8.6 / 5.4 % |
| w6055 | 2h | 194 | 10.0 / 13.0 / 21.6 | 6 · 3:17 4:22 5:47 6:36 7:48 8:22 9:2 | 6 · 3:17 4:22 5:47 6:36 7:48 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w6056 | 2h | 201 | 10.1 / 13.2 / 19.2 | 6 · 3:13 4:21 5:47 6:48 7:47 8:22 9:3 | 6 · 3:13 4:21 5:47 6:48 7:47 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w6057 | 2h | 205 | 9.9 / 12.4 / 20.1 | 6 · 3:11 4:26 5:44 6:45 7:50 8:25 9:4 | 6 · 3:11 4:26 5:44 6:45 7:50 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w6058 | 2h | 189 | 9.9 / 13.2 / 21.2 | 6 · 3:13 4:24 5:43 6:42 7:39 8:24 9:4 | 6 · 3:13 4:24 5:43 6:42 7:39 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w6059 | 2h | 186 | 9.9 / 13.0 / 20.6 | 6 · 3:12 4:21 5:43 6:40 7:43 8:22 9:5 | 6 · 3:12 4:21 5:43 6:40 7:43 8:22 9:5 | 18.2 / 8.6 / 5.4 % |
| w6060 | 2h | 200 | 9.9 / 12.9 / 20.5 | 6 · 3:15 4:23 5:43 6:43 7:49 8:23 9:4 | 6 · 3:15 4:23 5:43 6:43 7:49 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6061 | 2h | 194 | 9.9 / 13.2 / 20.9 | 6 · 3:14 4:27 5:42 6:39 7:46 8:22 9:4 | 6 · 3:14 4:27 5:42 6:39 7:46 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w6062 | 2h | 196 | 9.8 / 13.0 / 21.1 | 6 · 3:15 4:27 5:40 6:38 7:47 8:26 9:3 | 6 · 3:15 4:27 5:40 6:38 7:47 8:26 9:3 | 18.2 / 8.6 / 5.4 % |
| w6063 | 2h | 192 | 10.0 / 13.2 / 21.4 | 6 · 3:17 4:29 5:39 6:39 7:44 8:21 9:3 | 6 · 3:17 4:29 5:39 6:39 7:44 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w6064 | 2h | 195 | 9.9 / 12.9 / 21.3 | 6 · 3:15 4:25 5:39 6:44 7:47 8:22 9:3 | 6 · 3:15 4:25 5:39 6:44 7:47 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w6065 | 2h | 194 | 10.0 / 13.4 / 20.9 | 6 · 3:14 4:28 5:46 6:41 7:40 8:23 9:2 | 6 · 3:14 4:28 5:46 6:41 7:40 8:23 9:2 | 18.2 / 8.6 / 5.4 % |
| w6066 | 2h | 187 | 9.9 / 13.2 / 21.0 | 6 · 3:13 4:24 5:42 6:38 7:46 8:21 9:3 | 6 · 3:13 4:24 5:42 6:38 7:46 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w6067 | 2h | 193 | 10.0 / 13.0 / 21.0 | 6 · 3:13 4:24 5:41 6:39 7:51 8:21 9:4 | 6 · 3:13 4:24 5:41 6:39 7:51 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w6068 | 2h | 188 | 9.9 / 12.9 / 21.0 | 6 · 3:12 4:22 5:40 6:46 7:45 8:20 9:3 | 6 · 3:12 4:22 5:40 6:46 7:45 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w6069 | 2h | 203 | 9.9 / 12.8 / 20.5 | 6 · 3:13 4:23 5:45 6:45 7:49 8:23 9:5 | 6 · 3:13 4:23 5:45 6:45 7:49 8:23 9:5 | 18.2 / 8.6 / 5.4 % |
| w6070 | 2h | 197 | 9.9 / 13.2 / 20.4 | 6 · 3:13 4:27 5:46 6:39 7:44 8:24 9:4 | 6 · 3:13 4:27 5:46 6:39 7:44 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w6071 | 2h | 185 | 9.9 / 13.4 / 20.9 | 6 · 3:13 4:26 5:42 6:37 7:42 8:21 9:4 | 6 · 3:13 4:26 5:42 6:37 7:42 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w6072 | 2h | 183 | 10.1 / 13.1 / 21.4 | 6 · 3:16 4:21 5:40 6:37 7:44 8:23 9:2 | 6 · 3:16 4:21 5:40 6:37 7:44 8:23 9:2 | 18.2 / 8.6 / 5.4 % |
| w6073 | 2h | 189 | 10.1 / 13.3 / 21.6 | 6 · 3:18 4:24 5:44 6:38 7:44 8:17 9:4 | 6 · 3:18 4:24 5:44 6:38 7:44 8:17 9:4 | 18.2 / 8.6 / 5.4 % |
| w6074 | 2h | 187 | 9.8 / 12.8 / 21.3 | 6 · 3:16 4:20 5:38 6:43 7:43 8:23 9:4 | 6 · 3:16 4:20 5:38 6:43 7:43 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6075 | 2h | 192 | 10.0 / 13.0 / 20.9 | 6 · 3:13 4:30 5:40 6:34 7:52 8:20 9:3 | 6 · 3:13 4:30 5:40 6:34 7:52 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w6076 | 2h | 188 | 9.9 / 13.0 / 21.0 | 6 · 3:13 4:23 5:41 6:39 7:45 8:24 9:3 | 6 · 3:13 4:23 5:41 6:39 7:45 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6077 | 2h | 196 | 10.1 / 13.3 / 21.1 | 6 · 3:15 4:25 5:42 6:46 7:47 8:18 9:3 | 6 · 3:15 4:25 5:42 6:46 7:47 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w6078 | 2h | 183 | 9.8 / 12.6 / 18.3 | 6 · 3:12 4:21 5:39 6:39 7:42 8:26 9:4 | 6 · 3:12 4:21 5:39 6:39 7:42 8:26 9:4 | 18.2 / 8.6 / 5.4 % |
| w6079 | 2h | 192 | 10.1 / 13.2 / 20.9 | 6 · 3:12 4:28 5:41 6:47 7:42 8:19 9:3 | 6 · 3:12 4:28 5:41 6:47 7:42 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w6080 | 2h | 188 | 10.0 / 13.0 / 20.9 | 6 · 3:12 4:24 5:43 6:38 7:48 8:22 9:1 | 6 · 3:12 4:24 5:43 6:38 7:48 8:22 9:1 | 18.2 / 8.6 / 5.4 % |
| w6081 | 2h | 191 | 9.9 / 13.6 / 21.6 | 6 · 3:16 4:31 5:42 6:37 7:37 8:25 9:3 | 6 · 3:16 4:31 5:42 6:37 7:37 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w6082 | 2h | 196 | 10.0 / 13.3 / 21.0 | 6 · 3:14 4:24 5:45 6:37 7:54 8:19 9:3 | 6 · 3:14 4:24 5:45 6:37 7:54 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w6083 | 2h | 201 | 9.8 / 13.1 / 21.1 | 6 · 3:12 4:28 5:45 6:42 7:46 8:25 9:3 | 6 · 3:12 4:28 5:45 6:42 7:46 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w6084 | 2h | 194 | 9.9 / 12.8 / 21.4 | 6 · 3:17 4:25 5:39 6:38 7:48 8:23 9:4 | 6 · 3:17 4:25 5:39 6:38 7:48 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6085 | 2h | 195 | 9.9 / 13.4 / 21.1 | 6 · 3:14 4:27 5:45 6:40 7:44 8:21 9:4 | 6 · 3:14 4:27 5:45 6:40 7:44 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w6086 | 2h | 200 | 9.8 / 12.9 / 21.1 | 6 · 3:16 4:24 5:43 6:41 7:47 8:26 9:3 | 6 · 3:16 4:24 5:43 6:41 7:47 8:26 9:3 | 18.2 / 8.6 / 5.4 % |
| w6087 | 2h | 197 | 10.1 / 12.9 / 21.0 | 6 · 3:16 4:22 5:41 6:43 7:54 8:18 9:3 | 6 · 3:16 4:22 5:41 6:43 7:54 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w6088 | 2h | 193 | 9.9 / 13.3 / 21.1 | 6 · 3:15 4:27 5:41 6:37 7:44 8:26 9:3 | 6 · 3:15 4:27 5:41 6:37 7:44 8:26 9:3 | 18.2 / 8.6 / 5.4 % |
| w6089 | 2h | 195 | 9.9 / 12.4 / 21.0 | 6 · 3:15 4:24 5:38 6:41 7:50 8:23 9:4 | 6 · 3:15 4:24 5:38 6:41 7:50 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6090 | 2h | 200 | 9.9 / 12.4 / 21.6 | 6 · 3:17 4:24 5:36 6:41 7:54 8:24 9:4 | 6 · 3:17 4:24 5:36 6:41 7:54 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w6091 | 2h | 205 | 9.8 / 13.2 / 21.6 | 6 · 3:18 4:29 5:38 6:44 7:45 8:28 9:3 | 6 · 3:18 4:29 5:38 6:44 7:45 8:28 9:3 | 18.2 / 8.6 / 5.4 % |
| w6092 | 2h | 195 | 9.9 / 12.9 / 20.5 | 6 · 3:12 4:24 5:46 6:41 7:46 8:22 9:4 | 6 · 3:12 4:24 5:46 6:41 7:46 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w6093 | 2h | 194 | 10.1 / 13.3 / 21.0 | 6 · 3:14 4:27 5:43 6:43 7:46 8:19 9:2 | 6 · 3:14 4:27 5:43 6:43 7:46 8:19 9:2 | 18.2 / 8.6 / 5.4 % |
| w6094 | 2h | 183 | 10.1 / 13.2 / 20.9 | 6 · 3:13 4:25 5:39 6:40 7:45 8:18 9:3 | 6 · 3:13 4:25 5:39 6:40 7:45 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w6095 | 2h | 203 | 10.0 / 12.9 / 20.8 | 6 · 3:14 4:30 5:38 6:47 7:46 8:25 9:3 | 6 · 3:14 4:30 5:38 6:47 7:46 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w6096 | 2h | 197 | 9.9 / 13.2 / 20.9 | 6 · 3:15 4:23 5:44 6:43 7:43 8:25 9:4 | 6 · 3:15 4:23 5:44 6:43 7:43 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w6097 | 2h | 204 | 10.0 / 13.4 / 21.0 | 6 · 3:16 4:25 5:47 6:46 7:44 8:23 9:3 | 6 · 3:16 4:25 5:47 6:46 7:44 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6098 | 2h | 186 | 9.8 / 13.1 / 21.0 | 6 · 3:16 4:19 5:42 6:44 7:37 8:22 9:6 | 6 · 3:16 4:19 5:42 6:44 7:37 8:22 9:6 | 18.2 / 8.6 / 5.4 % |
| w6099 | 2h | 190 | 9.9 / 13.0 / 20.9 | 6 · 3:13 4:27 5:40 6:39 7:43 8:24 9:4 | 6 · 3:13 4:27 5:40 6:39 7:43 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w6100 | 2h | 189 | 10.0 / 12.9 / 21.1 | 6 · 3:15 4:22 5:42 6:42 7:45 8:18 9:5 | 6 · 3:15 4:22 5:42 6:42 7:45 8:18 9:5 | 18.2 / 8.6 / 5.4 % |
| w6101 | 2h | 198 | 10.1 / 13.3 / 21.0 | 6 · 3:14 4:26 5:47 6:40 7:49 8:19 9:3 | 6 · 3:14 4:26 5:47 6:40 7:49 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w6102 | 2h | 201 | 9.9 / 12.9 / 19.7 | 6 · 3:13 4:23 5:46 6:46 7:46 8:24 9:3 | 6 · 3:13 4:23 5:46 6:46 7:46 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6103 | 2h | 190 | 10.0 / 13.2 / 21.2 | 6 · 3:16 4:25 5:37 6:44 7:45 8:20 9:3 | 6 · 3:16 4:25 5:37 6:44 7:45 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w6104 | 2h | 190 | 9.9 / 13.4 / 20.9 | 6 · 3:12 4:25 5:47 6:42 7:38 8:23 9:3 | 6 · 3:12 4:25 5:47 6:42 7:38 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6105 | 2h | 200 | 9.9 / 13.0 / 20.9 | 6 · 3:14 4:27 5:45 6:38 7:50 8:24 9:2 | 6 · 3:14 4:27 5:45 6:38 7:50 8:24 9:2 | 18.2 / 8.6 / 5.4 % |
| w6106 | 2h | 190 | 9.9 / 13.1 / 21.1 | 6 · 3:16 4:22 5:38 6:44 7:41 8:25 9:4 | 6 · 3:16 4:22 5:38 6:44 7:41 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w6107 | 2h | 190 | 10.0 / 13.0 / 21.2 | 6 · 3:16 4:23 5:42 6:40 7:49 8:16 9:4 | 6 · 3:16 4:23 5:42 6:40 7:49 8:16 9:4 | 18.2 / 8.6 / 5.4 % |
| w6108 | 2h | 196 | 9.8 / 12.7 / 20.9 | 6 · 3:13 4:26 5:38 6:42 7:51 8:23 9:3 | 6 · 3:13 4:26 5:38 6:42 7:51 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6109 | 2h | 200 | 10.1 / 13.5 / 21.1 | 6 · 3:15 4:29 5:44 6:40 7:51 8:21 | 6 · 3:15 4:29 5:44 6:40 7:51 8:21 | 18.2 / 8.6 / 5.4 % |
| w6110 | 2h | 203 | 10.0 / 12.5 / 21.0 | 6 · 3:16 4:24 5:37 6:47 7:51 8:24 9:4 | 6 · 3:16 4:24 5:37 6:47 7:51 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w6111 | 2h | 193 | 9.9 / 13.1 / 21.1 | 6 · 3:13 4:28 5:38 6:45 7:43 8:21 9:5 | 6 · 3:13 4:28 5:38 6:45 7:43 8:21 9:5 | 18.2 / 8.6 / 5.4 % |
| w6112 | 2h | 193 | 10.0 / 12.8 / 21.1 | 6 · 3:15 4:25 5:35 6:41 7:51 8:23 9:3 | 6 · 3:15 4:25 5:35 6:41 7:51 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6113 | 2h | 184 | 9.8 / 13.0 / 21.5 | 6 · 3:15 4:23 5:37 6:40 7:43 8:23 9:3 | 6 · 3:15 4:23 5:37 6:40 7:43 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6114 | 2h | 190 | 9.9 / 12.9 / 21.2 | 6 · 3:17 4:23 5:35 6:47 7:43 8:20 9:5 | 6 · 3:17 4:23 5:35 6:47 7:43 8:20 9:5 | 18.2 / 8.6 / 5.4 % |
| w6115 | 2h | 203 | 10.1 / 13.4 / 20.9 | 6 · 3:14 4:27 5:47 6:48 7:45 8:20 9:2 | 6 · 3:14 4:27 5:47 6:48 7:45 8:20 9:2 | 18.2 / 8.6 / 5.4 % |
| w6116 | 2h | 186 | 9.8 / 13.2 / 21.8 | 6 · 3:17 4:23 5:44 6:33 7:45 8:20 9:4 | 6 · 3:17 4:23 5:44 6:33 7:45 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6117 | 2h | 188 | 10.0 / 13.0 / 21.1 | 6 · 3:15 4:26 5:38 6:40 7:44 8:24 9:1 | 6 · 3:15 4:26 5:38 6:40 7:44 8:24 9:1 | 18.2 / 8.6 / 5.4 % |
| w6118 | 2h | 185 | 9.9 / 13.2 / 20.1 | 6 · 3:13 4:21 5:44 6:38 7:41 8:25 9:3 | 6 · 3:13 4:21 5:44 6:38 7:41 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w6119 | 2h | 200 | 9.8 / 13.0 / 21.1 | 6 · 3:15 4:25 5:41 6:42 7:48 8:24 9:5 | 6 · 3:15 4:25 5:41 6:42 7:48 8:24 9:5 | 18.2 / 8.6 / 5.4 % |
| w6120 | 2h | 188 | 9.9 / 13.2 / 20.9 | 6 · 3:15 4:24 5:42 6:40 7:40 8:24 9:3 | 6 · 3:15 4:24 5:42 6:40 7:40 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6121 | 2h | 193 | 9.9 / 13.6 / 21.7 | 6 · 3:16 4:22 5:47 6:39 7:44 8:20 9:5 | 6 · 3:16 4:22 5:47 6:39 7:44 8:20 9:5 | 18.2 / 8.6 / 5.4 % |
| w6122 | 2h | 189 | 10.1 / 13.2 / 21.1 | 6 · 3:15 4:23 5:43 6:42 7:45 8:17 9:4 | 6 · 3:15 4:23 5:43 6:42 7:45 8:17 9:4 | 18.2 / 8.6 / 5.4 % |
| w6123 | 2h | 198 | 10.0 / 13.2 / 20.6 | 6 · 3:13 4:25 5:42 6:48 7:45 8:21 9:4 | 6 · 3:13 4:25 5:42 6:48 7:45 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w6124 | 2h | 195 | 9.9 / 13.0 / 21.1 | 6 · 3:15 4:24 5:39 6:44 7:44 8:27 9:2 | 6 · 3:15 4:24 5:39 6:44 7:44 8:27 9:2 | 18.2 / 8.6 / 5.4 % |
| w6125 | 2h | 198 | 10.1 / 13.4 / 20.9 | 6 · 3:14 4:26 5:46 6:44 7:45 8:21 9:2 | 6 · 3:14 4:26 5:46 6:44 7:45 8:21 9:2 | 18.2 / 8.6 / 5.4 % |
| w6126 | 2h | 195 | 9.8 / 13.1 / 21.1 | 6 · 3:16 4:24 5:36 6:46 7:48 8:21 9:4 | 6 · 3:16 4:24 5:36 6:46 7:48 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w6127 | 2h | 194 | 9.9 / 12.8 / 21.0 | 6 · 3:15 4:23 5:40 6:42 7:48 8:24 9:2 | 6 · 3:15 4:23 5:40 6:42 7:48 8:24 9:2 | 18.2 / 8.6 / 5.4 % |
| w6128 | 2h | 189 | 10.0 / 13.2 / 20.9 | 6 · 3:14 4:25 5:41 6:44 7:43 8:20 9:2 | 6 · 3:14 4:25 5:41 6:44 7:43 8:20 9:2 | 18.2 / 8.6 / 5.4 % |
| w6129 | 2h | 188 | 9.9 / 12.5 / 21.0 | 6 · 3:16 4:24 5:37 6:36 7:48 8:22 9:5 | 6 · 3:16 4:24 5:37 6:36 7:48 8:22 9:5 | 18.2 / 8.6 / 5.4 % |
| w6130 | 2h | 182 | 10.0 / 12.5 / 21.1 | 6 · 3:14 4:21 5:34 6:44 7:47 8:19 9:3 | 6 · 3:14 4:21 5:34 6:44 7:47 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w6131 | 2h | 198 | 10.0 / 13.2 / 21.2 | 6 · 3:15 4:26 5:44 6:45 7:45 8:20 9:3 | 6 · 3:15 4:26 5:44 6:45 7:45 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w6132 | 2h | 194 | 9.9 / 13.0 / 20.2 | 6 · 3:12 4:21 5:47 6:44 7:46 8:21 9:3 | 6 · 3:12 4:21 5:47 6:44 7:46 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w6133 | 2h | 195 | 10.0 / 13.3 / 21.1 | 6 · 3:15 4:28 5:39 6:46 7:43 8:22 9:2 | 6 · 3:15 4:28 5:39 6:46 7:43 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w6134 | 2h | 197 | 10.0 / 12.7 / 21.1 | 6 · 3:14 4:30 5:35 6:44 7:47 8:23 9:4 | 6 · 3:14 4:30 5:35 6:44 7:47 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6135 | 2h | 188 | 9.8 / 13.1 / 21.0 | 6 · 3:15 4:25 5:38 6:43 7:38 8:23 9:6 | 6 · 3:15 4:25 5:38 6:43 7:38 8:23 9:6 | 18.2 / 8.6 / 5.4 % |
| w6136 | 2h | 194 | 9.8 / 12.9 / 20.5 | 6 · 3:13 4:23 5:41 6:42 7:43 8:28 9:4 | 6 · 3:13 4:23 5:41 6:42 7:43 8:28 9:4 | 18.2 / 8.6 / 5.4 % |
| w6137 | 2h | 188 | 9.9 / 13.0 / 20.9 | 6 · 3:13 4:22 5:42 6:43 7:43 8:20 9:5 | 6 · 3:13 4:22 5:42 6:43 7:43 8:20 9:5 | 18.2 / 8.6 / 5.4 % |
| w6138 | 2h | 191 | 10.0 / 12.9 / 21.1 | 6 · 3:16 4:22 5:42 6:44 7:47 8:18 9:2 | 6 · 3:16 4:22 5:42 6:44 7:47 8:18 9:2 | 18.2 / 8.6 / 5.4 % |
| w6139 | 2h | 186 | 9.8 / 13.0 / 21.1 | 6 · 3:14 4:23 5:42 6:37 7:45 8:22 9:3 | 6 · 3:14 4:23 5:42 6:37 7:45 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w6140 | 2h | 186 | 10.0 / 13.3 / 21.1 | 6 · 3:15 4:26 5:38 6:40 7:42 8:22 9:3 | 6 · 3:15 4:26 5:38 6:40 7:42 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w6141 | 2h | 196 | 10.1 / 13.2 / 21.1 | 6 · 3:16 4:23 5:46 6:43 7:44 8:20 9:4 | 6 · 3:16 4:23 5:46 6:43 7:44 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6142 | 2h | 202 | 9.9 / 12.9 / 20.3 | 6 · 3:12 4:29 5:39 6:49 7:47 8:23 9:3 | 6 · 3:12 4:29 5:39 6:49 7:47 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6143 | 2h | 192 | 9.9 / 13.0 / 21.1 | 6 · 3:13 4:27 5:42 6:39 7:48 8:20 9:3 | 6 · 3:13 4:27 5:42 6:39 7:48 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w6144 | 2h | 192 | 10.0 / 13.0 / 20.9 | 6 · 3:14 4:23 5:40 6:46 7:46 8:19 9:4 | 6 · 3:14 4:23 5:40 6:46 7:46 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w6145 | 2h | 198 | 10.1 / 13.4 / 20.9 | 6 · 3:15 4:27 5:40 6:48 7:46 8:19 9:3 | 6 · 3:15 4:27 5:40 6:48 7:46 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w6146 | 2h | 198 | 10.0 / 12.9 / 20.9 | 6 · 3:13 4:24 5:42 6:47 7:48 8:20 9:4 | 6 · 3:13 4:24 5:42 6:47 7:48 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6147 | 2h | 189 | 10.0 / 13.3 / 21.2 | 6 · 3:16 4:26 5:40 6:39 7:49 8:17 9:2 | 6 · 3:16 4:26 5:40 6:39 7:49 8:17 9:2 | 18.2 / 8.6 / 5.4 % |
| w6148 | 2h | 195 | 9.9 / 12.9 / 21.0 | 6 · 3:13 4:27 5:40 6:43 7:46 8:26 | 6 · 3:13 4:27 5:40 6:43 7:46 8:26 | 18.2 / 8.6 / 5.4 % |
| w6149 | 2h | 194 | 9.9 / 13.4 / 20.9 | 6 · 3:14 4:26 5:44 6:44 7:42 8:21 9:3 | 6 · 3:14 4:26 5:44 6:44 7:42 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w6150 | 2h | 198 | 9.9 / 12.7 / 19.5 | 6 · 3:14 4:21 5:40 6:44 7:48 8:27 9:4 | 6 · 3:14 4:21 5:40 6:44 7:48 8:27 9:4 | 18.2 / 8.6 / 5.4 % |
| w6151 | 2h | 185 | 9.9 / 13.1 / 21.0 | 6 · 3:13 4:27 5:35 6:41 7:41 8:26 9:2 | 6 · 3:13 4:27 5:35 6:41 7:41 8:26 9:2 | 18.2 / 8.6 / 5.4 % |
| w6152 | 2h | 188 | 10.0 / 12.9 / 21.1 | 6 · 3:15 4:24 5:39 6:44 7:41 8:21 9:4 | 6 · 3:15 4:24 5:39 6:44 7:41 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w6153 | 2h | 196 | 9.9 / 13.0 / 21.1 | 6 · 3:15 4:26 5:42 6:41 7:47 8:21 9:4 | 6 · 3:15 4:26 5:42 6:41 7:47 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w6154 | 2h | 190 | 10.1 / 13.2 / 21.2 | 6 · 3:16 4:25 5:42 6:40 7:45 8:19 9:3 | 6 · 3:16 4:25 5:42 6:40 7:45 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w6155 | 2h | 194 | 10.1 / 13.3 / 21.4 | 6 · 3:16 4:25 5:43 6:43 7:46 8:16 9:5 | 6 · 3:16 4:25 5:43 6:43 7:46 8:16 9:5 | 18.2 / 8.6 / 5.4 % |
| w6156 | 2h | 187 | 10.0 / 12.9 / 20.6 | 6 · 3:15 4:21 5:36 6:46 7:46 8:18 9:5 | 6 · 3:15 4:21 5:36 6:46 7:46 8:18 9:5 | 18.2 / 8.6 / 5.4 % |
| w6157 | 2h | 187 | 9.9 / 13.4 / 20.6 | 6 · 3:12 4:25 5:45 6:35 7:45 8:20 9:5 | 6 · 3:12 4:25 5:45 6:35 7:45 8:20 9:5 | 18.2 / 8.6 / 5.4 % |
| w6158 | 2h | 195 | 9.9 / 12.6 / 20.7 | 6 · 3:13 4:25 5:43 6:38 7:49 8:21 9:6 | 6 · 3:13 4:25 5:43 6:38 7:49 8:21 9:6 | 18.2 / 8.6 / 5.4 % |
| w6159 | 2h | 190 | 10.1 / 13.3 / 21.1 | 6 · 3:15 4:24 5:42 6:42 7:50 8:15 9:2 | 6 · 3:15 4:24 5:42 6:42 7:50 8:15 9:2 | 18.2 / 8.6 / 5.4 % |
| w6160 | 2h | 211 | 10.0 / 13.4 / 21.1 | 6 · 3:17 4:30 5:48 6:46 7:46 8:23 9:1 | 6 · 3:17 4:30 5:48 6:46 7:46 8:23 9:1 | 18.2 / 8.6 / 5.4 % |
| w6161 | 2h | 188 | 9.9 / 13.6 / 21.1 | 6 · 3:15 4:27 5:42 6:40 7:40 8:20 9:4 | 6 · 3:15 4:27 5:42 6:40 7:40 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6162 | 2h | 194 | 10.0 / 12.9 / 21.1 | 6 · 3:16 4:19 5:43 6:44 7:48 8:20 9:4 | 6 · 3:16 4:19 5:43 6:44 7:48 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6163 | 2h | 194 | 9.9 / 12.8 / 21.4 | 6 · 3:16 4:22 5:40 6:45 7:48 8:18 9:5 | 6 · 3:16 4:22 5:40 6:45 7:48 8:18 9:5 | 18.2 / 8.6 / 5.4 % |
| w6164 | 2h | 183 | 9.9 / 12.9 / 20.9 | 6 · 3:11 4:25 5:39 6:41 7:43 8:20 9:4 | 6 · 3:11 4:25 5:39 6:41 7:43 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6165 | 2h | 194 | 10.0 / 12.9 / 21.1 | 6 · 3:15 4:25 5:40 6:38 7:52 8:22 9:2 | 6 · 3:15 4:25 5:40 6:38 7:52 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w6166 | 2h | 193 | 9.9 / 12.8 / 20.9 | 6 · 3:15 4:24 5:41 6:39 7:48 8:23 9:3 | 6 · 3:15 4:24 5:41 6:39 7:48 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6167 | 2h | 201 | 9.9 / 12.9 / 20.5 | 6 · 3:14 4:25 5:45 6:41 7:50 8:23 9:3 | 6 · 3:14 4:25 5:45 6:41 7:50 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w6168 | 2h | 200 | 10.0 / 13.0 / 20.9 | 6 · 3:14 4:26 5:44 6:42 7:50 8:22 9:2 | 6 · 3:14 4:26 5:44 6:42 7:50 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w6169 | 2h | 194 | 9.8 / 13.3 / 21.7 | 6 · 3:16 4:26 5:40 6:43 7:41 8:25 9:3 | 6 · 3:16 4:26 5:40 6:43 7:41 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w6170 | 2h | 199 | 9.8 / 13.1 / 21.3 | 6 · 3:18 4:25 5:41 6:43 7:45 8:23 9:4 | 6 · 3:18 4:25 5:41 6:43 7:45 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w6171 | 2h | 192 | 10.0 / 13.3 / 21.1 | 6 · 3:17 4:25 5:42 6:43 7:39 8:22 9:4 | 6 · 3:17 4:25 5:42 6:43 7:39 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w6172 | 2h | 189 | 9.7 / 12.9 / 21.1 | 6 · 3:14 4:24 5:39 6:39 7:44 8:26 9:3 | 6 · 3:14 4:24 5:39 6:39 7:44 8:26 9:3 | 18.2 / 8.6 / 5.4 % |
| w6173 | 2h | 191 | 9.7 / 12.9 / 21.2 | 6 · 3:15 4:27 5:38 6:34 7:48 8:25 9:4 | 6 · 3:15 4:27 5:38 6:34 7:48 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w6174 | 2h | 178 | 9.7 / 13.3 / 21.0 | 6 · 3:14 4:23 5:39 6:34 7:37 8:26 9:5 | 6 · 3:14 4:23 5:39 6:34 7:37 8:26 9:5 | 18.2 / 8.6 / 5.4 % |
| w6175 | 2h | 201 | 9.9 / 12.9 / 21.5 | 6 · 3:17 4:24 5:38 6:46 7:46 8:27 9:3 | 6 · 3:17 4:24 5:38 6:46 7:46 8:27 9:3 | 18.2 / 8.6 / 5.4 % |
| w6176 | 2h | 197 | 9.9 / 12.9 / 20.1 | 6 · 3:15 4:20 5:43 6:46 7:46 8:24 9:3 | 6 · 3:15 4:20 5:43 6:46 7:46 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6177 | 2h | 199 | 9.9 / 13.2 / 21.0 | 6 · 3:15 4:27 5:44 6:39 7:48 8:22 9:4 | 6 · 3:15 4:27 5:44 6:39 7:48 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w6178 | 2h | 201 | 9.7 / 12.8 / 21.0 | 6 · 3:15 4:26 5:38 6:45 7:46 8:25 9:6 | 6 · 3:15 4:26 5:38 6:45 7:46 8:25 9:6 | 18.2 / 8.6 / 5.4 % |
| w6179 | 2h | 189 | 10.0 / 13.3 / 21.1 | 6 · 3:14 4:22 5:45 6:41 7:46 8:17 9:4 | 6 · 3:14 4:22 5:45 6:41 7:46 8:17 9:4 | 18.2 / 8.6 / 5.4 % |
| w6180 | 2h | 188 | 9.9 / 13.4 / 21.0 | 6 · 3:14 4:25 5:45 6:39 7:40 8:24 9:1 | 6 · 3:14 4:25 5:45 6:39 7:40 8:24 9:1 | 18.2 / 8.6 / 5.4 % |
| w6181 | 2h | 201 | 10.0 / 13.0 / 20.5 | 6 · 3:14 4:23 5:44 6:47 7:49 8:20 9:4 | 6 · 3:14 4:23 5:44 6:47 7:49 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6182 | 2h | 197 | 9.8 / 12.9 / 21.0 | 6 · 3:14 4:29 5:38 6:39 7:48 8:24 9:5 | 6 · 3:14 4:29 5:38 6:39 7:48 8:24 9:5 | 18.2 / 8.6 / 5.4 % |
| w6183 | 2h | 198 | 10.0 / 12.9 / 21.1 | 6 · 3:15 4:23 5:41 6:45 7:48 8:22 9:4 | 6 · 3:15 4:23 5:41 6:45 7:48 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w6184 | 2h | 192 | 10.0 / 13.2 / 20.9 | 6 · 3:14 4:24 5:42 6:44 7:46 8:21 9:1 | 6 · 3:14 4:24 5:42 6:44 7:46 8:21 9:1 | 18.2 / 8.6 / 5.4 % |
| w6185 | 2h | 189 | 10.0 / 12.9 / 20.4 | 6 · 3:11 4:25 5:42 6:38 7:49 8:22 9:2 | 6 · 3:11 4:25 5:42 6:38 7:49 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w6186 | 2h | 194 | 10.0 / 13.1 / 21.0 | 6 · 3:14 4:25 5:44 6:43 7:44 8:23 9:1 | 6 · 3:14 4:25 5:44 6:43 7:44 8:23 9:1 | 18.2 / 8.6 / 5.4 % |
| w6187 | 2h | 184 | 9.9 / 13.3 / 21.4 | 6 · 3:14 4:26 5:40 6:40 7:40 8:20 9:4 | 6 · 3:14 4:26 5:40 6:40 7:40 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6188 | 2h | 198 | 9.8 / 12.5 / 21.0 | 6 · 3:13 4:29 5:39 6:44 7:43 8:28 9:2 | 6 · 3:13 4:29 5:39 6:44 7:43 8:28 9:2 | 18.2 / 8.6 / 5.4 % |
| w6189 | 2h | 190 | 10.0 / 13.3 / 21.0 | 6 · 3:10 4:31 5:42 6:41 7:42 8:20 9:4 | 6 · 3:10 4:31 5:42 6:41 7:42 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w6190 | 2h | 193 | 9.9 / 12.9 / 19.7 | 6 · 3:13 4:25 5:38 6:42 7:50 8:23 9:2 | 6 · 3:13 4:25 5:38 6:42 7:50 8:23 9:2 | 18.2 / 8.6 / 5.4 % |
| w6191 | 2h | 181 | 9.8 / 13.0 / 21.0 | 6 · 3:14 4:20 5:39 6:40 7:41 8:24 9:3 | 6 · 3:14 4:20 5:39 6:40 7:41 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w6192 | 2h | 201 | 9.9 / 12.8 / 20.5 | 6 · 3:14 4:23 5:41 6:43 7:51 8:25 9:4 | 6 · 3:14 4:23 5:41 6:43 7:51 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w6193 | 2h | 187 | 9.8 / 12.7 / 20.9 | 6 · 3:14 4:24 5:38 6:39 7:43 8:25 9:4 | 6 · 3:14 4:24 5:38 6:39 7:43 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w6194 | 2h | 186 | 10.1 / 13.3 / 21.0 | 6 · 3:13 4:27 5:40 6:42 7:45 8:15 9:4 | 6 · 3:13 4:27 5:40 6:42 7:45 8:15 9:4 | 18.2 / 8.6 / 5.4 % |
| w6195 | 2h | 190 | 9.8 / 13.2 / 20.4 | 6 · 3:11 4:23 5:45 6:43 7:42 8:24 9:2 | 6 · 3:11 4:23 5:45 6:43 7:42 8:24 9:2 | 18.2 / 8.6 / 5.4 % |
| w6196 | 2h | 199 | 10.0 / 12.9 / 19.2 | 6 · 3:13 4:25 5:43 6:46 7:46 8:22 9:4 | 6 · 3:13 4:25 5:43 6:46 7:46 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w6197 | 2h | 185 | 9.9 / 12.9 / 20.9 | 6 · 3:14 4:24 5:38 6:36 7:45 8:26 9:2 | 6 · 3:14 4:24 5:38 6:36 7:45 8:26 9:2 | 18.2 / 8.6 / 5.4 % |
| w6198 | 2h | 192 | 10.0 / 13.4 / 21.1 | 6 · 3:17 4:28 5:37 6:41 7:46 8:19 9:4 | 6 · 3:17 4:28 5:37 6:41 7:46 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w6199 | 2h | 196 | 9.8 / 13.0 / 20.9 | 6 · 3:14 4:26 5:43 6:36 7:48 8:24 9:5 | 6 · 3:14 4:26 5:43 6:36 7:48 8:24 9:5 | 18.2 / 8.6 / 5.4 % |
| w6999 | 2h | 252 | 10.0 / 13.3 / 21.1 | 6 · 3:21 4:33 5:56 6:55 7:56 8:27 9:4 | 6 · 3:21 4:33 5:56 6:55 7:56 8:27 9:4 | 18.2 / 8.6 / 5.4 % |
| w7999 | 2h | 170 | 10.5 / 14.1 / 21.9 | 5 · 3:15 4:27 5:45 6:41 7:30 8:11 9:1 | 5 · 3:15 4:27 5:45 6:41 7:30 8:11 9:1 | 18.2 / 8.6 / 5.4 % |
| w8999 | 2h | 112 | 11.3 / 15.1 / 22.1 | 5 · 3:12 4:19 5:35 6:26 7:19 8:1 | 5 · 3:12 4:19 5:35 6:26 7:19 8:1 | 18.2 / 8.6 / 5.4 % |
| w9000 | 2h | 206 | 10.1 / 13.0 / 20.9 | 6 · 3:30 4:24 5:41 6:39 7:50 8:20 9:2 | 6 · 3:30 4:24 5:41 6:39 7:50 8:20 9:2 | 18.2 / 8.6 / 5.4 % |
| w9001 | 2h | 206 | 9.8 / 13.0 / 21.1 | 6 · 3:28 4:26 5:41 6:42 7:40 8:24 9:5 | 6 · 3:28 4:26 5:41 6:42 7:40 8:24 9:5 | 18.2 / 8.6 / 5.4 % |
| w9002 | 2h | 197 | 9.9 / 12.8 / 20.7 | 6 · 3:23 4:20 5:42 6:39 7:48 8:20 9:5 | 6 · 3:23 4:20 5:42 6:39 7:48 8:20 9:5 | 18.2 / 8.6 / 5.4 % |
| w9003 | 2h | 195 | 10.0 / 13.2 / 21.3 | 6 · 3:24 4:21 5:41 6:43 7:44 8:21 9:1 | 6 · 3:24 4:21 5:41 6:43 7:44 8:21 9:1 | 18.2 / 8.6 / 5.4 % |
| w9004 | 2h | 193 | 10.0 / 13.4 / 21.1 | 6 · 3:24 4:31 5:38 6:39 7:38 8:19 9:4 | 6 · 3:24 4:31 5:38 6:39 7:38 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w9005 | 2h | 201 | 10.1 / 13.2 / 21.0 | 6 · 3:23 4:23 5:41 6:46 7:46 8:19 9:3 | 6 · 3:23 4:23 5:41 6:46 7:46 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9006 | 2h | 206 | 10.0 / 13.4 / 20.8 | 6 · 3:26 4:25 5:45 6:44 7:44 8:18 9:4 | 6 · 3:26 4:25 5:45 6:44 7:44 8:18 9:4 | 18.2 / 8.6 / 5.4 % |
| w9007 | 2h | 196 | 10.1 / 13.3 / 21.1 | 6 · 3:27 4:27 5:38 6:40 7:43 8:20 9:1 | 6 · 3:27 4:27 5:38 6:40 7:43 8:20 9:1 | 18.2 / 8.6 / 5.4 % |
| w9008 | 2h | 194 | 10.0 / 12.9 / 21.1 | 6 · 3:26 4:21 5:36 6:40 7:47 8:20 9:4 | 6 · 3:26 4:21 5:36 6:40 7:47 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w9009 | 2h | 196 | 10.0 / 12.8 / 20.7 | 6 · 3:25 4:22 5:41 6:37 7:48 8:21 9:2 | 6 · 3:25 4:22 5:41 6:37 7:48 8:21 9:2 | 18.2 / 8.6 / 5.4 % |
| w9010 | 2h | 204 | 10.1 / 13.3 / 21.1 | 6 · 3:24 4:25 5:45 6:43 7:46 8:18 9:3 | 6 · 3:24 4:25 5:45 6:43 7:46 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w9011 | 2h | 207 | 10.1 / 13.1 / 21.1 | 6 · 3:27 4:28 5:39 6:44 7:48 8:18 9:3 | 6 · 3:27 4:28 5:39 6:44 7:48 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w9012 | 2h | 198 | 9.9 / 13.3 / 21.3 | 6 · 3:27 4:25 5:42 6:36 7:44 8:21 9:3 | 6 · 3:27 4:25 5:42 6:36 7:44 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w9013 | 2h | 200 | 10.0 / 13.4 / 21.1 | 6 · 3:27 4:24 5:42 6:40 7:44 8:18 9:5 | 6 · 3:27 4:24 5:42 6:40 7:44 8:18 9:5 | 18.2 / 8.6 / 5.4 % |
| w9014 | 2h | 201 | 10.1 / 13.0 / 20.9 | 6 · 3:23 4:25 5:41 6:41 7:50 8:18 9:3 | 6 · 3:23 4:25 5:41 6:41 7:50 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w9015 | 2h | 196 | 10.1 / 13.4 / 21.1 | 6 · 3:24 4:22 5:46 6:37 7:45 8:19 9:3 | 6 · 3:24 4:22 5:46 6:37 7:45 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9016 | 2h | 198 | 10.0 / 13.4 / 21.1 | 6 · 3:26 4:23 5:42 6:44 7:43 8:17 9:3 | 6 · 3:26 4:23 5:42 6:44 7:43 8:17 9:3 | 18.2 / 8.6 / 5.4 % |
| w9017 | 2h | 205 | 9.9 / 12.9 / 21.1 | 6 · 3:27 4:27 5:38 6:39 7:48 8:24 9:2 | 6 · 3:27 4:27 5:38 6:39 7:48 8:24 9:2 | 18.2 / 8.6 / 5.4 % |
| w9018 | 2h | 200 | 9.9 / 13.1 / 21.4 | 6 · 3:28 4:24 5:39 6:42 7:41 8:23 9:3 | 6 · 3:28 4:24 5:39 6:42 7:41 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w9019 | 2h | 187 | 9.9 / 13.2 / 21.1 | 6 · 3:24 4:21 5:42 6:38 7:39 8:18 9:5 | 6 · 3:24 4:21 5:42 6:38 7:39 8:18 9:5 | 18.2 / 8.6 / 5.4 % |
| w9020 | 2h | 206 | 10.1 / 13.4 / 20.9 | 6 · 3:26 4:26 5:44 6:42 7:46 8:17 9:5 | 6 · 3:26 4:26 5:44 6:42 7:46 8:17 9:5 | 18.2 / 8.6 / 5.4 % |
| w9021 | 2h | 194 | 9.9 / 13.1 / 21.0 | 6 · 3:21 4:23 5:45 6:36 7:46 8:20 9:3 | 6 · 3:21 4:23 5:45 6:36 7:46 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w9022 | 2h | 209 | 9.9 / 13.3 / 21.0 | 6 · 3:26 4:27 5:43 6:43 7:44 8:23 9:3 | 6 · 3:26 4:27 5:43 6:43 7:44 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w9023 | 2h | 198 | 10.0 / 12.9 / 20.6 | 6 · 3:23 4:22 5:38 6:43 7:46 8:22 9:4 | 6 · 3:23 4:22 5:38 6:43 7:46 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9024 | 2h | 199 | 10.0 / 12.8 / 21.1 | 6 · 3:27 4:22 5:43 6:35 7:46 8:22 9:4 | 6 · 3:27 4:22 5:43 6:35 7:46 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9025 | 2h | 200 | 10.0 / 12.7 / 19.9 | 6 · 3:24 4:21 5:45 6:36 7:49 8:21 9:4 | 6 · 3:24 4:21 5:45 6:36 7:49 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w9026 | 2h | 212 | 10.0 / 12.9 / 20.6 | 6 · 3:24 4:28 5:43 6:45 7:49 8:21 9:2 | 6 · 3:24 4:28 5:43 6:45 7:49 8:21 9:2 | 18.2 / 8.6 / 5.4 % |
| w9027 | 2h | 198 | 9.7 / 12.8 / 21.1 | 6 · 3:24 4:22 5:38 6:41 7:46 8:23 9:4 | 6 · 3:24 4:22 5:38 6:41 7:46 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w9028 | 2h | 207 | 9.9 / 13.2 / 21.6 | 6 · 3:28 4:26 5:41 6:40 7:43 8:25 9:4 | 6 · 3:28 4:26 5:41 6:40 7:43 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w9029 | 2h | 195 | 10.0 / 13.6 / 21.8 | 6 · 3:29 4:24 5:40 6:37 7:41 8:22 9:2 | 6 · 3:29 4:24 5:40 6:37 7:41 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w9030 | 2h | 198 | 9.9 / 13.0 / 20.0 | 6 · 3:21 4:21 5:43 6:43 7:45 8:22 9:3 | 6 · 3:21 4:21 5:43 6:43 7:45 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w9031 | 2h | 196 | 10.1 / 13.3 / 21.0 | 6 · 3:27 4:22 5:43 6:39 7:43 8:19 9:3 | 6 · 3:27 4:22 5:43 6:39 7:43 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9032 | 2h | 202 | 9.8 / 12.8 / 19.6 | 6 · 3:28 4:22 5:39 6:42 7:43 8:25 9:3 | 6 · 3:28 4:22 5:39 6:42 7:43 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w9033 | 2h | 206 | 9.9 / 13.0 / 20.5 | 6 · 3:24 4:26 5:45 6:41 7:44 8:22 9:4 | 6 · 3:24 4:26 5:45 6:41 7:44 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9034 | 2h | 192 | 9.9 / 12.4 / 21.1 | 6 · 3:25 4:19 5:35 6:42 7:49 8:17 9:5 | 6 · 3:25 4:19 5:35 6:42 7:49 8:17 9:5 | 18.2 / 8.6 / 5.4 % |
| w9035 | 2h | 207 | 10.1 / 13.0 / 21.1 | 6 · 3:28 4:26 5:41 6:42 7:47 8:19 9:4 | 6 · 3:28 4:26 5:41 6:42 7:47 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w9036 | 2h | 200 | 10.1 / 13.0 / 20.4 | 6 · 3:25 4:21 5:40 6:45 7:43 8:22 9:4 | 6 · 3:25 4:21 5:40 6:45 7:43 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9037 | 2h | 194 | 9.9 / 13.1 / 21.4 | 6 · 3:25 4:22 5:38 6:37 7:46 8:22 9:4 | 6 · 3:25 4:22 5:38 6:37 7:46 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9038 | 2h | 205 | 10.0 / 12.9 / 21.3 | 6 · 3:24 4:26 5:42 6:40 7:49 8:21 9:3 | 6 · 3:24 4:26 5:42 6:40 7:49 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w9039 | 2h | 201 | 10.1 / 12.9 / 20.5 | 6 · 3:24 4:22 5:38 6:46 7:50 8:19 9:2 | 6 · 3:24 4:22 5:38 6:46 7:50 8:19 9:2 | 18.2 / 8.6 / 5.4 % |
| w9040 | 2h | 211 | 9.9 / 13.2 / 20.4 | 6 · 3:21 4:27 5:48 6:42 7:45 8:24 9:4 | 6 · 3:21 4:27 5:48 6:42 7:45 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w9041 | 2h | 204 | 10.1 / 13.4 / 20.9 | 6 · 3:23 4:26 5:44 6:45 7:46 8:17 9:3 | 6 · 3:23 4:26 5:44 6:45 7:46 8:17 9:3 | 18.2 / 8.6 / 5.4 % |
| w9042 | 2h | 196 | 10.0 / 12.7 / 19.5 | 6 · 3:20 4:21 5:42 6:40 7:47 8:23 9:3 | 6 · 3:20 4:21 5:42 6:40 7:47 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w9043 | 2h | 201 | 10.1 / 13.3 / 21.1 | 6 · 3:29 4:24 5:38 6:47 7:42 8:17 9:4 | 6 · 3:29 4:24 5:38 6:47 7:42 8:17 9:4 | 18.2 / 8.6 / 5.4 % |
| w9044 | 2h | 206 | 10.2 / 13.6 / 21.1 | 6 · 3:28 4:25 5:45 6:45 7:43 8:17 9:3 | 6 · 3:28 4:25 5:45 6:45 7:43 8:17 9:3 | 18.2 / 8.6 / 5.4 % |
| w9045 | 2h | 209 | 9.9 / 12.8 / 21.1 | 6 · 3:25 4:25 5:39 6:45 7:44 8:26 9:5 | 6 · 3:25 4:25 5:39 6:45 7:44 8:26 9:5 | 18.2 / 8.6 / 5.4 % |
| w9046 | 2h | 201 | 9.9 / 13.3 / 21.1 | 6 · 3:25 4:26 5:40 6:42 7:41 8:22 9:5 | 6 · 3:25 4:26 5:40 6:42 7:41 8:22 9:5 | 18.2 / 8.6 / 5.4 % |
| w9047 | 2h | 199 | 9.9 / 13.2 / 21.1 | 6 · 3:23 4:26 5:43 6:35 7:45 8:24 9:3 | 6 · 3:23 4:26 5:43 6:35 7:45 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w9048 | 2h | 200 | 10.0 / 13.4 / 21.1 | 6 · 3:25 4:29 5:38 6:41 7:46 8:20 9:1 | 6 · 3:25 4:29 5:38 6:41 7:46 8:20 9:1 | 18.2 / 8.6 / 5.4 % |
| w9049 | 2h | 194 | 10.1 / 12.9 / 21.3 | 6 · 3:23 4:25 5:32 6:47 7:47 8:16 9:4 | 6 · 3:23 4:25 5:32 6:47 7:47 8:16 9:4 | 18.2 / 8.6 / 5.4 % |
| w9050 | 2h | 203 | 10.0 / 12.9 / 19.8 | 6 · 3:24 4:22 5:42 6:42 7:49 8:20 9:4 | 6 · 3:24 4:22 5:42 6:42 7:49 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w9051 | 2h | 199 | 10.0 / 13.0 / 21.3 | 6 · 3:29 4:22 5:39 6:40 7:43 8:23 9:3 | 6 · 3:29 4:22 5:39 6:40 7:43 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w9052 | 2h | 212 | 10.0 / 13.2 / 21.1 | 6 · 3:27 4:27 5:42 6:44 7:46 8:23 9:3 | 6 · 3:27 4:27 5:42 6:44 7:46 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w9053 | 2h | 207 | 9.9 / 13.0 / 21.1 | 6 · 3:29 4:24 5:42 6:44 7:41 8:24 9:3 | 6 · 3:29 4:24 5:42 6:44 7:41 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w9054 | 2h | 212 | 10.0 / 13.2 / 21.0 | 6 · 3:25 4:28 5:44 6:44 7:45 8:21 9:5 | 6 · 3:25 4:28 5:44 6:44 7:45 8:21 9:5 | 18.2 / 8.6 / 5.4 % |
| w9055 | 2h | 202 | 10.0 / 13.0 / 21.5 | 6 · 3:26 4:21 5:47 6:36 7:48 8:22 9:2 | 6 · 3:26 4:21 5:47 6:36 7:48 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w9056 | 2h | 212 | 10.1 / 13.2 / 19.3 | 6 · 3:25 4:21 5:47 6:48 7:47 8:21 9:3 | 6 · 3:25 4:21 5:47 6:48 7:47 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w9057 | 2h | 215 | 9.9 / 12.4 / 20.6 | 6 · 3:21 4:26 5:44 6:45 7:50 8:25 9:4 | 6 · 3:21 4:26 5:44 6:45 7:50 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w9058 | 2h | 199 | 9.9 / 13.2 / 21.2 | 6 · 3:25 4:23 5:43 6:42 7:39 8:23 9:4 | 6 · 3:25 4:23 5:43 6:42 7:39 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w9059 | 2h | 196 | 9.9 / 13.0 / 20.2 | 6 · 3:24 4:20 5:43 6:40 7:43 8:21 9:5 | 6 · 3:24 4:20 5:43 6:40 7:43 8:21 9:5 | 18.2 / 8.6 / 5.4 % |
| w9060 | 2h | 212 | 9.9 / 12.9 / 20.6 | 6 · 3:30 4:22 5:43 6:42 7:49 8:22 9:4 | 6 · 3:30 4:22 5:43 6:42 7:49 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9061 | 2h | 206 | 9.9 / 13.3 / 21.0 | 6 · 3:26 4:27 5:42 6:39 7:46 8:22 9:4 | 6 · 3:26 4:27 5:42 6:39 7:46 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9062 | 2h | 205 | 9.8 / 13.1 / 21.1 | 6 · 3:26 4:26 5:40 6:37 7:47 8:26 9:3 | 6 · 3:26 4:26 5:40 6:37 7:47 8:26 9:3 | 18.2 / 8.6 / 5.4 % |
| w9063 | 2h | 200 | 10.1 / 13.1 / 21.1 | 6 · 3:27 4:28 5:39 6:39 7:44 8:20 9:3 | 6 · 3:27 4:28 5:39 6:39 7:44 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w9064 | 2h | 204 | 10.0 / 12.9 / 21.1 | 6 · 3:26 4:24 5:39 6:44 7:47 8:21 9:3 | 6 · 3:26 4:24 5:39 6:44 7:47 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w9065 | 2h | 203 | 10.1 / 13.4 / 20.9 | 6 · 3:26 4:27 5:46 6:40 7:40 8:22 9:2 | 6 · 3:26 4:27 5:46 6:40 7:40 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w9066 | 2h | 196 | 9.9 / 13.1 / 20.9 | 6 · 3:23 4:23 5:42 6:38 7:46 8:21 9:3 | 6 · 3:23 4:23 5:42 6:38 7:46 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w9067 | 2h | 203 | 10.0 / 13.0 / 20.9 | 6 · 3:24 4:23 5:41 6:39 7:51 8:21 9:4 | 6 · 3:24 4:23 5:41 6:39 7:51 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w9068 | 2h | 198 | 9.9 / 12.9 / 20.9 | 6 · 3:25 4:21 5:40 6:45 7:45 8:19 9:3 | 6 · 3:25 4:21 5:40 6:45 7:45 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9069 | 2h | 212 | 9.9 / 12.9 / 20.5 | 6 · 3:24 4:22 5:45 6:45 7:49 8:22 9:5 | 6 · 3:24 4:22 5:45 6:45 7:49 8:22 9:5 | 18.2 / 8.6 / 5.4 % |
| w9070 | 2h | 206 | 9.9 / 13.3 / 20.9 | 6 · 3:23 4:27 5:46 6:39 7:44 8:23 9:4 | 6 · 3:23 4:27 5:46 6:39 7:44 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w9071 | 2h | 192 | 9.9 / 13.4 / 20.9 | 6 · 3:22 4:25 5:42 6:36 7:42 8:21 9:4 | 6 · 3:22 4:25 5:42 6:36 7:42 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w9072 | 2h | 188 | 10.1 / 13.1 / 21.2 | 6 · 3:23 4:20 5:40 6:37 7:44 8:22 9:2 | 6 · 3:23 4:20 5:40 6:37 7:44 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w9073 | 2h | 198 | 10.1 / 13.3 / 21.7 | 6 · 3:29 4:23 5:44 6:38 7:44 8:16 9:4 | 6 · 3:29 4:23 5:44 6:38 7:44 8:16 9:4 | 18.2 / 8.6 / 5.4 % |
| w9074 | 2h | 198 | 9.8 / 12.8 / 21.3 | 6 · 3:27 4:20 5:38 6:43 7:43 8:23 9:4 | 6 · 3:27 4:20 5:38 6:43 7:43 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w9075 | 2h | 201 | 10.1 / 13.1 / 21.1 | 6 · 3:23 4:30 5:40 6:34 7:52 8:19 9:3 | 6 · 3:23 4:30 5:40 6:34 7:52 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9076 | 2h | 198 | 9.9 / 13.0 / 20.9 | 6 · 3:25 4:22 5:41 6:38 7:45 8:24 9:3 | 6 · 3:25 4:22 5:41 6:38 7:45 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w9077 | 2h | 204 | 10.1 / 13.3 / 20.9 | 6 · 3:24 4:24 5:42 6:46 7:47 8:18 9:3 | 6 · 3:24 4:24 5:42 6:46 7:47 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w9078 | 2h | 194 | 9.7 / 12.7 / 18.3 | 6 · 3:24 4:21 5:39 6:39 7:42 8:25 9:4 | 6 · 3:24 4:21 5:39 6:39 7:42 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w9079 | 2h | 205 | 10.1 / 13.2 / 20.9 | 6 · 3:26 4:27 5:41 6:47 7:42 8:19 9:3 | 6 · 3:26 4:27 5:41 6:47 7:42 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9080 | 2h | 195 | 10.0 / 13.0 / 20.9 | 6 · 3:20 4:24 5:43 6:38 7:48 8:21 9:1 | 6 · 3:20 4:24 5:43 6:38 7:48 8:21 9:1 | 18.2 / 8.6 / 5.4 % |
| w9081 | 2h | 199 | 9.9 / 13.6 / 21.5 | 6 · 3:25 4:30 5:42 6:37 7:37 8:25 9:3 | 6 · 3:25 4:30 5:42 6:37 7:37 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w9082 | 2h | 202 | 10.0 / 13.3 / 21.0 | 6 · 3:21 4:23 5:45 6:37 7:54 8:19 9:3 | 6 · 3:21 4:23 5:45 6:37 7:54 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9083 | 2h | 210 | 9.8 / 13.1 / 20.6 | 6 · 3:24 4:27 5:45 6:41 7:46 8:24 9:3 | 6 · 3:24 4:27 5:45 6:41 7:46 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w9084 | 2h | 203 | 9.9 / 12.8 / 21.5 | 6 · 3:26 4:25 5:39 6:38 7:48 8:23 9:4 | 6 · 3:26 4:25 5:39 6:38 7:48 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w9085 | 2h | 203 | 9.9 / 13.3 / 20.9 | 6 · 3:24 4:26 5:45 6:40 7:44 8:20 9:4 | 6 · 3:24 4:26 5:45 6:40 7:44 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w9086 | 2h | 207 | 9.8 / 13.0 / 21.1 | 6 · 3:25 4:24 5:43 6:40 7:47 8:25 9:3 | 6 · 3:25 4:24 5:43 6:40 7:47 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w9087 | 2h | 204 | 10.1 / 12.9 / 20.9 | 6 · 3:24 4:22 5:41 6:43 7:54 8:17 9:3 | 6 · 3:24 4:22 5:41 6:43 7:54 8:17 9:3 | 18.2 / 8.6 / 5.4 % |
| w9088 | 2h | 204 | 9.9 / 13.3 / 21.1 | 6 · 3:27 4:27 5:41 6:37 7:44 8:25 9:3 | 6 · 3:27 4:27 5:41 6:37 7:44 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w9089 | 2h | 205 | 9.9 / 12.4 / 21.0 | 6 · 3:28 4:23 5:38 6:40 7:50 8:22 9:4 | 6 · 3:28 4:23 5:38 6:40 7:50 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9090 | 2h | 210 | 9.9 / 12.4 / 21.6 | 6 · 3:29 4:24 5:36 6:40 7:54 8:23 9:4 | 6 · 3:29 4:24 5:36 6:40 7:54 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w9091 | 2h | 213 | 9.7 / 13.2 / 21.6 | 6 · 3:29 4:28 5:38 6:43 7:45 8:27 9:3 | 6 · 3:29 4:28 5:38 6:43 7:45 8:27 9:3 | 18.2 / 8.6 / 5.4 % |
| w9092 | 2h | 204 | 9.9 / 12.9 / 20.5 | 6 · 3:22 4:23 5:46 6:41 7:46 8:22 9:4 | 6 · 3:22 4:23 5:46 6:41 7:46 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9093 | 2h | 202 | 10.1 / 13.3 / 20.9 | 6 · 3:24 4:26 5:43 6:43 7:46 8:18 9:2 | 6 · 3:24 4:26 5:43 6:43 7:46 8:18 9:2 | 18.2 / 8.6 / 5.4 % |
| w9094 | 2h | 192 | 10.1 / 13.2 / 21.0 | 6 · 3:24 4:24 5:39 6:39 7:45 8:18 9:3 | 6 · 3:24 4:24 5:39 6:39 7:45 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w9095 | 2h | 213 | 10.0 / 12.9 / 20.9 | 6 · 3:25 4:30 5:38 6:46 7:46 8:25 9:3 | 6 · 3:25 4:30 5:38 6:46 7:46 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w9096 | 2h | 205 | 9.9 / 13.3 / 20.9 | 6 · 3:24 4:23 5:44 6:43 7:43 8:24 9:4 | 6 · 3:24 4:23 5:44 6:43 7:43 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w9097 | 2h | 214 | 10.0 / 13.4 / 20.8 | 6 · 3:27 4:25 5:47 6:46 7:44 8:22 9:3 | 6 · 3:27 4:25 5:47 6:46 7:44 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w9098 | 2h | 194 | 9.7 / 13.1 / 20.9 | 6 · 3:27 4:18 5:42 6:43 7:37 8:21 9:6 | 6 · 3:27 4:18 5:42 6:43 7:37 8:21 9:6 | 18.2 / 8.6 / 5.4 % |
| w9099 | 2h | 198 | 9.9 / 13.0 / 20.9 | 6 · 3:23 4:26 5:40 6:39 7:43 8:23 9:4 | 6 · 3:23 4:26 5:40 6:39 7:43 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w9100 | 2h | 200 | 10.0 / 13.0 / 21.1 | 6 · 3:27 4:22 5:42 6:42 7:45 8:17 9:5 | 6 · 3:27 4:22 5:42 6:42 7:45 8:17 9:5 | 18.2 / 8.6 / 5.4 % |
| w9101 | 2h | 204 | 10.1 / 13.3 / 20.9 | 6 · 3:22 4:25 5:47 6:40 7:49 8:18 9:3 | 6 · 3:22 4:25 5:47 6:40 7:49 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w9102 | 2h | 208 | 10.0 / 13.0 / 19.8 | 6 · 3:21 4:23 5:46 6:46 7:46 8:23 9:3 | 6 · 3:21 4:23 5:46 6:46 7:46 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w9103 | 2h | 199 | 10.0 / 13.3 / 21.3 | 6 · 3:27 4:25 5:37 6:43 7:45 8:19 9:3 | 6 · 3:27 4:25 5:37 6:43 7:45 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9104 | 2h | 199 | 9.9 / 13.4 / 20.9 | 6 · 3:22 4:25 5:47 6:42 7:38 8:22 9:3 | 6 · 3:22 4:25 5:47 6:42 7:38 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w9105 | 2h | 208 | 9.9 / 13.1 / 20.9 | 6 · 3:24 4:26 5:45 6:37 7:50 8:24 9:2 | 6 · 3:24 4:26 5:45 6:37 7:50 8:24 9:2 | 18.2 / 8.6 / 5.4 % |
| w9106 | 2h | 196 | 9.9 / 13.1 / 21.0 | 6 · 3:22 4:22 5:38 6:44 7:41 8:25 9:4 | 6 · 3:22 4:22 5:38 6:44 7:41 8:25 9:4 | 18.2 / 8.6 / 5.4 % |
| w9107 | 2h | 200 | 10.1 / 13.0 / 21.2 | 6 · 3:27 4:23 5:42 6:40 7:49 8:15 9:4 | 6 · 3:27 4:23 5:42 6:40 7:49 8:15 9:4 | 18.2 / 8.6 / 5.4 % |
| w9108 | 2h | 206 | 9.8 / 12.7 / 20.9 | 6 · 3:25 4:25 5:38 6:42 7:51 8:22 9:3 | 6 · 3:25 4:25 5:38 6:42 7:51 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w9109 | 2h | 208 | 10.1 / 13.5 / 21.1 | 6 · 3:24 4:29 5:44 6:40 7:51 8:20 | 6 · 3:24 4:29 5:44 6:40 7:51 8:20 | 18.2 / 8.6 / 5.4 % |
| w9110 | 2h | 214 | 10.0 / 12.5 / 21.1 | 6 · 3:29 4:23 5:37 6:47 7:51 8:23 9:4 | 6 · 3:29 4:23 5:37 6:47 7:51 8:23 9:4 | 18.2 / 8.6 / 5.4 % |
| w9111 | 2h | 203 | 9.9 / 13.2 / 21.1 | 6 · 3:24 4:28 5:38 6:44 7:43 8:21 9:5 | 6 · 3:24 4:28 5:38 6:44 7:43 8:21 9:5 | 18.2 / 8.6 / 5.4 % |
| w9112 | 2h | 199 | 10.0 / 12.8 / 21.0 | 6 · 3:23 4:24 5:35 6:41 7:51 8:22 9:3 | 6 · 3:23 4:24 5:35 6:41 7:51 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w9113 | 2h | 192 | 9.8 / 13.0 / 21.1 | 6 · 3:24 4:23 5:37 6:40 7:43 8:22 9:3 | 6 · 3:24 4:23 5:37 6:40 7:43 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w9114 | 2h | 199 | 9.9 / 12.9 / 21.3 | 6 · 3:27 4:23 5:35 6:47 7:43 8:19 9:5 | 6 · 3:27 4:23 5:35 6:47 7:43 8:19 9:5 | 18.2 / 8.6 / 5.4 % |
| w9115 | 2h | 212 | 10.1 / 13.4 / 20.9 | 6 · 3:25 4:26 5:47 6:48 7:45 8:19 9:2 | 6 · 3:25 4:26 5:47 6:48 7:45 8:19 9:2 | 18.2 / 8.6 / 5.4 % |
| w9116 | 2h | 193 | 9.9 / 13.2 / 21.8 | 6 · 3:25 4:23 5:44 6:33 7:45 8:19 9:4 | 6 · 3:25 4:23 5:44 6:33 7:45 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w9117 | 2h | 197 | 10.0 / 13.0 / 21.0 | 6 · 3:27 4:25 5:38 6:39 7:44 8:23 9:1 | 6 · 3:27 4:25 5:38 6:39 7:44 8:23 9:1 | 18.2 / 8.6 / 5.4 % |
| w9118 | 2h | 195 | 9.9 / 13.2 / 20.1 | 6 · 3:24 4:20 5:44 6:38 7:41 8:25 9:3 | 6 · 3:24 4:20 5:44 6:38 7:41 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w9119 | 2h | 209 | 9.8 / 13.0 / 21.1 | 6 · 3:24 4:25 5:41 6:42 7:48 8:24 9:5 | 6 · 3:24 4:25 5:41 6:42 7:48 8:24 9:5 | 18.2 / 8.6 / 5.4 % |
| w9120 | 2h | 197 | 9.9 / 13.2 / 20.9 | 6 · 3:26 4:23 5:42 6:40 7:40 8:23 9:3 | 6 · 3:26 4:23 5:42 6:40 7:40 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w9121 | 2h | 202 | 9.9 / 13.6 / 21.1 | 6 · 3:27 4:21 5:47 6:39 7:44 8:19 9:5 | 6 · 3:27 4:21 5:47 6:39 7:44 8:19 9:5 | 18.2 / 8.6 / 5.4 % |
| w9122 | 2h | 198 | 10.1 / 13.2 / 21.1 | 6 · 3:25 4:23 5:43 6:42 7:45 8:16 9:4 | 6 · 3:25 4:23 5:43 6:42 7:45 8:16 9:4 | 18.2 / 8.6 / 5.4 % |
| w9123 | 2h | 205 | 10.0 / 13.2 / 19.9 | 6 · 3:22 4:24 5:42 6:48 7:45 8:20 9:4 | 6 · 3:22 4:24 5:42 6:48 7:45 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w9124 | 2h | 204 | 9.9 / 13.0 / 21.1 | 6 · 3:26 4:23 5:39 6:44 7:44 8:26 9:2 | 6 · 3:26 4:23 5:39 6:44 7:44 8:26 9:2 | 18.2 / 8.6 / 5.4 % |
| w9125 | 2h | 207 | 10.1 / 13.4 / 20.4 | 6 · 3:25 4:25 5:46 6:43 7:45 8:21 9:2 | 6 · 3:25 4:25 5:46 6:43 7:45 8:21 9:2 | 18.2 / 8.6 / 5.4 % |
| w9126 | 2h | 203 | 9.8 / 13.1 / 21.1 | 6 · 3:26 4:23 5:36 6:46 7:48 8:20 9:4 | 6 · 3:26 4:23 5:36 6:46 7:48 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w9127 | 2h | 201 | 10.0 / 12.8 / 21.0 | 6 · 3:23 4:23 5:40 6:42 7:48 8:23 9:2 | 6 · 3:23 4:23 5:40 6:42 7:48 8:23 9:2 | 18.2 / 8.6 / 5.4 % |
| w9128 | 2h | 199 | 10.1 / 13.2 / 20.9 | 6 · 3:26 4:24 5:41 6:44 7:43 8:19 9:2 | 6 · 3:26 4:24 5:41 6:44 7:43 8:19 9:2 | 18.2 / 8.6 / 5.4 % |
| w9129 | 2h | 197 | 9.9 / 12.5 / 21.0 | 6 · 3:25 4:24 5:37 6:36 7:48 8:22 9:5 | 6 · 3:25 4:24 5:37 6:36 7:48 8:22 9:5 | 18.2 / 8.6 / 5.4 % |
| w9130 | 2h | 190 | 10.0 / 12.5 / 21.1 | 6 · 3:23 4:20 5:34 6:44 7:47 8:19 9:3 | 6 · 3:23 4:20 5:34 6:44 7:47 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9131 | 2h | 208 | 10.1 / 13.2 / 21.1 | 6 · 3:27 4:25 5:44 6:45 7:45 8:19 9:3 | 6 · 3:27 4:25 5:44 6:45 7:45 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9132 | 2h | 203 | 9.9 / 13.0 / 20.2 | 6 · 3:22 4:20 5:47 6:44 7:46 8:21 9:3 | 6 · 3:22 4:20 5:47 6:44 7:46 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w9133 | 2h | 206 | 10.0 / 13.3 / 21.1 | 6 · 3:27 4:28 5:39 6:46 7:43 8:21 9:2 | 6 · 3:27 4:28 5:39 6:46 7:43 8:21 9:2 | 18.2 / 8.6 / 5.4 % |
| w9134 | 2h | 207 | 10.0 / 12.7 / 21.1 | 6 · 3:25 4:30 5:35 6:44 7:47 8:22 9:4 | 6 · 3:25 4:30 5:35 6:44 7:47 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9135 | 2h | 197 | 9.8 / 13.2 / 21.0 | 6 · 3:26 4:25 5:38 6:42 7:38 8:22 9:6 | 6 · 3:26 4:25 5:38 6:42 7:38 8:22 9:6 | 18.2 / 8.6 / 5.4 % |
| w9136 | 2h | 202 | 9.8 / 12.9 / 20.5 | 6 · 3:22 4:23 5:41 6:41 7:43 8:28 9:4 | 6 · 3:22 4:23 5:41 6:41 7:43 8:28 9:4 | 18.2 / 8.6 / 5.4 % |
| w9137 | 2h | 197 | 10.0 / 13.0 / 20.7 | 6 · 3:24 4:21 5:42 6:43 7:43 8:19 9:5 | 6 · 3:24 4:21 5:42 6:43 7:43 8:19 9:5 | 18.2 / 8.6 / 5.4 % |
| w9138 | 2h | 198 | 10.1 / 12.9 / 21.1 | 6 · 3:25 4:21 5:42 6:44 7:47 8:17 9:2 | 6 · 3:25 4:21 5:42 6:44 7:47 8:17 9:2 | 18.2 / 8.6 / 5.4 % |
| w9139 | 2h | 196 | 9.9 / 13.2 / 21.1 | 6 · 3:26 4:23 5:42 6:36 7:45 8:21 9:3 | 6 · 3:26 4:23 5:42 6:36 7:45 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w9140 | 2h | 195 | 10.0 / 13.4 / 21.1 | 6 · 3:25 4:26 5:38 6:40 7:42 8:21 9:3 | 6 · 3:25 4:26 5:38 6:40 7:42 8:21 9:3 | 18.2 / 8.6 / 5.4 % |
| w9141 | 2h | 205 | 10.1 / 13.2 / 21.1 | 6 · 3:27 4:22 5:46 6:43 7:44 8:19 9:4 | 6 · 3:27 4:22 5:46 6:43 7:44 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w9142 | 2h | 209 | 10.0 / 12.9 / 19.9 | 6 · 3:21 4:29 5:39 6:48 7:47 8:22 9:3 | 6 · 3:21 4:29 5:39 6:48 7:47 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w9143 | 2h | 199 | 9.9 / 13.0 / 21.0 | 6 · 3:22 4:26 5:42 6:38 7:48 8:20 9:3 | 6 · 3:22 4:26 5:42 6:38 7:48 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w9144 | 2h | 201 | 10.0 / 13.0 / 21.1 | 6 · 3:24 4:23 5:40 6:46 7:46 8:18 9:4 | 6 · 3:24 4:23 5:40 6:46 7:46 8:18 9:4 | 18.2 / 8.6 / 5.4 % |
| w9145 | 2h | 209 | 10.1 / 13.4 / 21.1 | 6 · 3:27 4:27 5:40 6:48 7:46 8:18 9:3 | 6 · 3:27 4:27 5:40 6:48 7:46 8:18 9:3 | 18.2 / 8.6 / 5.4 % |
| w9146 | 2h | 208 | 10.0 / 12.9 / 20.7 | 6 · 3:24 4:23 5:42 6:47 7:48 8:20 9:4 | 6 · 3:24 4:23 5:42 6:47 7:48 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w9147 | 2h | 197 | 10.1 / 13.3 / 21.0 | 6 · 3:26 4:25 5:40 6:39 7:49 8:16 9:2 | 6 · 3:26 4:25 5:40 6:39 7:49 8:16 9:2 | 18.2 / 8.6 / 5.4 % |
| w9148 | 2h | 208 | 9.9 / 12.9 / 21.0 | 6 · 3:27 4:26 5:40 6:43 7:46 8:26 | 6 · 3:27 4:26 5:40 6:43 7:46 8:26 | 18.2 / 8.6 / 5.4 % |
| w9149 | 2h | 205 | 9.9 / 13.4 / 20.9 | 6 · 3:27 4:25 5:44 6:44 7:42 8:20 9:3 | 6 · 3:27 4:25 5:44 6:44 7:42 8:20 9:3 | 18.2 / 8.6 / 5.4 % |
| w9150 | 2h | 209 | 9.9 / 12.7 / 19.5 | 6 · 3:25 4:21 5:40 6:44 7:48 8:27 9:4 | 6 · 3:25 4:21 5:40 6:44 7:48 8:27 9:4 | 18.2 / 8.6 / 5.4 % |
| w9151 | 2h | 195 | 9.9 / 13.2 / 21.0 | 6 · 3:24 4:27 5:35 6:41 7:41 8:25 9:2 | 6 · 3:24 4:27 5:35 6:41 7:41 8:25 9:2 | 18.2 / 8.6 / 5.4 % |
| w9152 | 2h | 197 | 10.0 / 13.0 / 21.1 | 6 · 3:25 4:24 5:39 6:44 7:41 8:20 9:4 | 6 · 3:25 4:24 5:39 6:44 7:41 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w9153 | 2h | 205 | 9.9 / 13.0 / 21.1 | 6 · 3:26 4:25 5:42 6:41 7:47 8:20 9:4 | 6 · 3:26 4:25 5:42 6:41 7:47 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w9154 | 2h | 197 | 10.1 / 13.2 / 21.1 | 6 · 3:24 4:24 5:42 6:40 7:45 8:19 9:3 | 6 · 3:24 4:24 5:42 6:40 7:45 8:19 9:3 | 18.2 / 8.6 / 5.4 % |
| w9155 | 2h | 202 | 10.2 / 13.4 / 21.4 | 6 · 3:25 4:25 5:43 6:43 7:46 8:15 9:5 | 6 · 3:25 4:25 5:43 6:43 7:46 8:15 9:5 | 18.2 / 8.6 / 5.4 % |
| w9156 | 2h | 196 | 10.0 / 12.9 / 20.6 | 6 · 3:25 4:21 5:36 6:46 7:46 8:17 9:5 | 6 · 3:25 4:21 5:36 6:46 7:46 8:17 9:5 | 18.2 / 8.6 / 5.4 % |
| w9157 | 2h | 194 | 9.9 / 13.4 / 20.2 | 6 · 3:21 4:24 5:45 6:35 7:45 8:19 9:5 | 6 · 3:21 4:24 5:45 6:35 7:45 8:19 9:5 | 18.2 / 8.6 / 5.4 % |
| w9158 | 2h | 204 | 9.9 / 12.7 / 20.9 | 6 · 3:23 4:25 5:43 6:38 7:49 8:20 9:6 | 6 · 3:23 4:25 5:43 6:38 7:49 8:20 9:6 | 18.2 / 8.6 / 5.4 % |
| w9159 | 2h | 201 | 10.1 / 13.3 / 21.0 | 6 · 3:28 4:23 5:42 6:42 7:50 8:14 9:2 | 6 · 3:28 4:23 5:42 6:42 7:50 8:14 9:2 | 18.2 / 8.6 / 5.4 % |
| w9160 | 2h | 218 | 10.1 / 13.4 / 21.1 | 6 · 3:27 4:29 5:48 6:45 7:46 8:22 9:1 | 6 · 3:27 4:29 5:48 6:45 7:46 8:22 9:1 | 18.2 / 8.6 / 5.4 % |
| w9161 | 2h | 198 | 9.9 / 13.6 / 21.1 | 6 · 3:26 4:27 5:42 6:40 7:40 8:19 9:4 | 6 · 3:26 4:27 5:42 6:40 7:40 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w9162 | 2h | 205 | 10.1 / 13.0 / 21.1 | 6 · 3:29 4:19 5:43 6:43 7:48 8:19 9:4 | 6 · 3:29 4:19 5:43 6:43 7:48 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w9163 | 2h | 202 | 10.0 / 12.8 / 21.2 | 6 · 3:27 4:21 5:40 6:44 7:48 8:17 9:5 | 6 · 3:27 4:21 5:40 6:44 7:48 8:17 9:5 | 18.2 / 8.6 / 5.4 % |
| w9164 | 2h | 193 | 9.9 / 12.9 / 20.8 | 6 · 3:22 4:24 5:39 6:41 7:43 8:20 9:4 | 6 · 3:22 4:24 5:39 6:41 7:43 8:20 9:4 | 18.2 / 8.6 / 5.4 % |
| w9165 | 2h | 201 | 10.0 / 12.9 / 21.1 | 6 · 3:24 4:24 5:40 6:38 7:52 8:21 9:2 | 6 · 3:24 4:24 5:40 6:38 7:52 8:21 9:2 | 18.2 / 8.6 / 5.4 % |
| w9166 | 2h | 203 | 10.0 / 13.0 / 21.0 | 6 · 3:26 4:24 5:41 6:39 7:48 8:22 9:3 | 6 · 3:26 4:24 5:41 6:39 7:48 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w9167 | 2h | 212 | 10.0 / 13.0 / 20.9 | 6 · 3:26 4:25 5:45 6:41 7:50 8:22 9:3 | 6 · 3:26 4:25 5:45 6:41 7:50 8:22 9:3 | 18.2 / 8.6 / 5.4 % |
| w9168 | 2h | 209 | 10.0 / 13.0 / 21.0 | 6 · 3:24 4:26 5:44 6:42 7:50 8:21 9:2 | 6 · 3:24 4:26 5:44 6:42 7:50 8:21 9:2 | 18.2 / 8.6 / 5.4 % |
| w9169 | 2h | 204 | 9.8 / 13.3 / 21.7 | 6 · 3:27 4:26 5:40 6:43 7:41 8:24 9:3 | 6 · 3:27 4:26 5:40 6:43 7:41 8:24 9:3 | 18.2 / 8.6 / 5.4 % |
| w9170 | 2h | 207 | 9.9 / 13.2 / 21.3 | 6 · 3:27 4:25 5:41 6:43 7:45 8:22 9:4 | 6 · 3:27 4:25 5:41 6:43 7:45 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9171 | 2h | 198 | 10.0 / 13.3 / 21.1 | 6 · 3:23 4:25 5:42 6:43 7:39 8:22 9:4 | 6 · 3:23 4:25 5:42 6:43 7:39 8:22 9:4 | 18.2 / 8.6 / 5.4 % |
| w9172 | 2h | 199 | 9.7 / 12.9 / 21.1 | 6 · 3:26 4:23 5:39 6:39 7:44 8:25 9:3 | 6 · 3:26 4:23 5:39 6:39 7:44 8:25 9:3 | 18.2 / 8.6 / 5.4 % |
| w9173 | 2h | 199 | 9.7 / 13.0 / 21.5 | 6 · 3:24 4:27 5:38 6:34 7:48 8:24 9:4 | 6 · 3:24 4:27 5:38 6:34 7:48 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w9174 | 2h | 187 | 9.7 / 13.4 / 21.1 | 6 · 3:25 4:23 5:39 6:33 7:37 8:25 9:5 | 6 · 3:25 4:23 5:39 6:33 7:37 8:25 9:5 | 18.2 / 8.6 / 5.4 % |
| w9175 | 2h | 211 | 10.0 / 12.9 / 21.2 | 6 · 3:29 4:23 5:38 6:46 7:46 8:26 9:3 | 6 · 3:29 4:23 5:38 6:46 7:46 8:26 9:3 | 18.2 / 8.6 / 5.4 % |
| w9176 | 2h | 208 | 9.9 / 13.0 / 20.2 | 6 · 3:27 4:20 5:43 6:46 7:46 8:23 9:3 | 6 · 3:27 4:20 5:43 6:46 7:46 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w9177 | 2h | 209 | 10.0 / 13.2 / 21.1 | 6 · 3:26 4:27 5:44 6:39 7:48 8:21 9:4 | 6 · 3:26 4:27 5:44 6:39 7:48 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w9178 | 2h | 212 | 9.7 / 12.9 / 21.1 | 6 · 3:27 4:26 5:38 6:45 7:46 8:24 9:6 | 6 · 3:27 4:26 5:38 6:45 7:46 8:24 9:6 | 18.2 / 8.6 / 5.4 % |
| w9179 | 2h | 197 | 10.0 / 13.4 / 21.1 | 6 · 3:23 4:22 5:45 6:41 7:46 8:16 9:4 | 6 · 3:23 4:22 5:45 6:41 7:46 8:16 9:4 | 18.2 / 8.6 / 5.4 % |
| w9180 | 2h | 197 | 10.0 / 13.4 / 21.0 | 6 · 3:25 4:24 5:45 6:39 7:40 8:23 9:1 | 6 · 3:25 4:24 5:45 6:39 7:40 8:23 9:1 | 18.2 / 8.6 / 5.4 % |
| w9181 | 2h | 210 | 10.1 / 13.0 / 20.6 | 6 · 3:24 4:23 5:44 6:47 7:49 8:19 9:4 | 6 · 3:24 4:23 5:44 6:47 7:49 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w9182 | 2h | 204 | 9.8 / 12.9 / 21.0 | 6 · 3:21 4:29 5:38 6:39 7:48 8:24 9:5 | 6 · 3:21 4:29 5:38 6:39 7:48 8:24 9:5 | 18.2 / 8.6 / 5.4 % |
| w9183 | 2h | 207 | 10.0 / 12.9 / 21.0 | 6 · 3:25 4:23 5:41 6:45 7:48 8:21 9:4 | 6 · 3:25 4:23 5:41 6:45 7:48 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w9184 | 2h | 201 | 10.1 / 13.3 / 21.1 | 6 · 3:24 4:24 5:42 6:44 7:46 8:20 9:1 | 6 · 3:24 4:24 5:42 6:44 7:46 8:20 9:1 | 18.2 / 8.6 / 5.4 % |
| w9185 | 2h | 196 | 10.0 / 12.9 / 20.6 | 6 · 3:19 4:25 5:42 6:38 7:49 8:21 9:2 | 6 · 3:19 4:25 5:42 6:38 7:49 8:21 9:2 | 18.2 / 8.6 / 5.4 % |
| w9186 | 2h | 200 | 10.0 / 13.0 / 20.8 | 6 · 3:21 4:24 5:44 6:43 7:44 8:23 9:1 | 6 · 3:21 4:24 5:44 6:43 7:44 8:23 9:1 | 18.2 / 8.6 / 5.4 % |
| w9187 | 2h | 194 | 9.9 / 13.3 / 21.4 | 6 · 3:26 4:26 5:40 6:39 7:40 8:19 9:4 | 6 · 3:26 4:26 5:40 6:39 7:40 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w9188 | 2h | 207 | 9.9 / 12.6 / 21.0 | 6 · 3:24 4:29 5:39 6:43 7:43 8:27 9:2 | 6 · 3:24 4:29 5:39 6:43 7:43 8:27 9:2 | 18.2 / 8.6 / 5.4 % |
| w9189 | 2h | 199 | 10.0 / 13.3 / 20.9 | 6 · 3:21 4:30 5:42 6:41 7:42 8:19 9:4 | 6 · 3:21 4:30 5:42 6:41 7:42 8:19 9:4 | 18.2 / 8.6 / 5.4 % |
| w9190 | 2h | 202 | 10.0 / 12.9 / 19.8 | 6 · 3:23 4:25 5:38 6:42 7:50 8:22 9:2 | 6 · 3:23 4:25 5:38 6:42 7:50 8:22 9:2 | 18.2 / 8.6 / 5.4 % |
| w9191 | 2h | 189 | 9.8 / 13.0 / 20.9 | 6 · 3:24 4:19 5:39 6:40 7:41 8:23 9:3 | 6 · 3:24 4:19 5:39 6:40 7:41 8:23 9:3 | 18.2 / 8.6 / 5.4 % |
| w9192 | 2h | 212 | 9.9 / 12.9 / 20.5 | 6 · 3:27 4:22 5:41 6:43 7:51 8:24 9:4 | 6 · 3:27 4:22 5:41 6:43 7:51 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w9193 | 2h | 196 | 9.8 / 12.8 / 20.9 | 6 · 3:24 4:24 5:38 6:39 7:43 8:24 9:4 | 6 · 3:24 4:24 5:38 6:39 7:43 8:24 9:4 | 18.2 / 8.6 / 5.4 % |
| w9194 | 2h | 195 | 10.1 / 13.3 / 21.1 | 6 · 3:23 4:27 5:40 6:42 7:45 8:14 9:4 | 6 · 3:23 4:27 5:40 6:42 7:45 8:14 9:4 | 18.2 / 8.6 / 5.4 % |
| w9195 | 2h | 200 | 9.8 / 13.3 / 20.6 | 6 · 3:22 4:23 5:45 6:43 7:42 8:23 9:2 | 6 · 3:22 4:23 5:45 6:43 7:42 8:23 9:2 | 18.2 / 8.6 / 5.4 % |
| w9196 | 2h | 207 | 10.0 / 12.9 / 19.2 | 6 · 3:22 4:25 5:43 6:46 7:46 8:21 9:4 | 6 · 3:22 4:25 5:43 6:46 7:46 8:21 9:4 | 18.2 / 8.6 / 5.4 % |
| w9197 | 2h | 195 | 9.9 / 12.9 / 20.9 | 6 · 3:24 4:24 5:38 6:36 7:45 8:26 9:2 | 6 · 3:24 4:24 5:38 6:36 7:45 8:26 9:2 | 18.2 / 8.6 / 5.4 % |
| w9198 | 2h | 203 | 10.0 / 13.4 / 21.1 | 6 · 3:29 4:28 5:37 6:41 7:46 8:18 9:4 | 6 · 3:29 4:28 5:37 6:41 7:46 8:18 9:4 | 18.2 / 8.6 / 5.4 % |
| w9199 | 2h | 208 | 9.8 / 13.0 / 20.9 | 6 · 3:27 4:25 5:43 6:36 7:48 8:24 9:5 | 6 · 3:27 4:25 5:43 6:36 7:48 8:24 9:5 | 18.2 / 8.6 / 5.4 % |
| w9999 | 2h | 263 | 10.0 / 13.3 / 21.1 | 6 · 3:34 4:33 5:56 6:54 7:56 8:26 9:4 | 6 · 3:34 4:33 5:56 6:54 7:56 8:26 9:4 | 18.2 / 8.6 / 5.4 % |
